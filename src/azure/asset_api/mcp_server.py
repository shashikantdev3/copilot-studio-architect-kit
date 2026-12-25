"""A small, read-only MCP server for the Fernhollow vendor catalogue. Standard library only.

It is written by hand so that you can read every step of the protocol in one file (module 07).
For a production server use an official MCP SDK or the Azure Functions MCP extension instead:
they follow protocol changes for you.

It speaks Streamable HTTP and answers both kinds of client:
  2026-07-28            no handshake; every request carries its version in "_meta" and in headers
  2025-11-25 and older  the client sends "initialize" first

It keeps no sessions, opens no streams and writes nothing.
Specification: https://modelcontextprotocol.io/specification/2026-07-28
"""

from __future__ import annotations

import base64
import binascii
import json
import logging
from collections.abc import Mapping
from dataclasses import dataclass, field
from urllib.parse import urlsplit

from vendors import (
    VENDOR_CODE_PATTERN,
    Vendor,
    approved_in_category,
    categories,
    normalise_code,
)

LOG = logging.getLogger(__name__)

SERVER_INFO = {"name": "fernhollow-vendor-catalogue", "version": "1.0.0"}
INSTRUCTIONS = "Read-only vendor catalogue of Fernhollow Wind Services. It cannot create, approve or buy anything."
MODERN_VERSION = "2026-07-28"
LEGACY_VERSIONS = ["2025-11-25", "2025-06-18", "2025-03-26"]  # newest first
SUPPORTED_VERSIONS = [MODERN_VERSION, *LEGACY_VERSIONS]
META = "io.modelcontextprotocol/"
MAX_BODY_BYTES = 64 * 1024
TOOL_LIST_TTL_MS = 3_600_000  # clients may cache the tool list for an hour

PARSE_ERROR, INVALID_REQUEST, METHOD_NOT_FOUND, INVALID_PARAMS = -32700, -32600, -32601, -32602
HEADER_MISMATCH, UNSUPPORTED_VERSION = -32020, -32022

TOOLS = [
    {
        "name": "check_vendor",
        "title": "Check one vendor",
        "description": (
            "Use this tool to check one Fernhollow vendor by its code (V- and 3 digits): what it sells, "
            "whether it is approved, whether its items are safety-critical, and what the buyer does next. "
            "Do not use it to compare prices or to place an order."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {"vendor_code": {"type": "string", "description": "Vendor code, for example V-006."}},
            "required": ["vendor_code"],
            "additionalProperties": False,
        },
    },
    {
        "name": "find_approved_vendors",
        "title": "Find approved vendors",
        "description": (
            "Use this tool to list the approved Fernhollow vendors for a kind of item, for example "
            "'lifting gear' or 'hand tools'. It never returns vendors that are not approved."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "category": {"type": "string", "description": "The kind of item, or a part of the category name."}
            },
            "required": ["category"],
            "additionalProperties": False,
        },
    },
]
for _tool in TOOLS:
    _tool["annotations"] = {"readOnlyHint": True, "destructiveHint": False, "openWorldHint": False}


@dataclass(frozen=True)
class Reply:
    """An HTTP answer without any web framework in it."""

    status: int
    body: dict | None = None
    headers: dict[str, str] = field(default_factory=dict)


class RpcError(Exception):
    def __init__(self, code: int, message: str, status: int = 200, data: dict | None = None):
        super().__init__(message)
        self.code, self.message, self.status, self.data = code, message, status, data


def handle(
    http_method: str,
    headers: Mapping[str, str],
    body: bytes,
    vendors: dict[str, Vendor],
    allowed_origins: frozenset[str] = frozenset(),
) -> Reply:
    """Answer one HTTP request to the MCP endpoint."""
    head = {name.lower(): value.strip() for name, value in headers.items()}
    origin = head.get("origin")
    if origin and origin.lower() not in allowed_origins:
        return Reply(403)  # a browser page on another site; agents send no Origin header
    if http_method.upper() != "POST":
        return Reply(405, headers={"Allow": "POST"})
    if len(body) > MAX_BODY_BYTES:
        return Reply(413)
    request_id = None
    try:
        message = _parse(body)
        request_id = message.get("id")
        if request_id is None:
            return Reply(202)  # a notification: accept it, nothing to do
        modern = _check_version(message, head)
        result = _dispatch(message, modern, vendors)
        return Reply(200, {"jsonrpc": "2.0", "id": request_id, "result": result})
    except RpcError as error:
        detail: dict = {"code": error.code, "message": error.message}
        if error.data:
            detail["data"] = error.data
        return Reply(error.status, {"jsonrpc": "2.0", "id": request_id, "error": detail})


def _parse(body: bytes) -> dict:
    try:
        message = json.loads(body)
    except (UnicodeDecodeError, json.JSONDecodeError, RecursionError):
        raise RpcError(PARSE_ERROR, "The body is not valid JSON.", 400) from None
    if (
        not isinstance(message, dict)
        or message.get("jsonrpc") != "2.0"
        or not isinstance(message.get("method"), str)
        or not isinstance(message.get("params", {}), dict)
        or isinstance(message.get("id"), (bool, float, list, dict))
    ):
        raise RpcError(INVALID_REQUEST, "The body must be one JSON-RPC 2.0 request or notification.", 400)
    return message


def _check_version(message: dict, head: dict[str, str]) -> bool:
    """Return True for a 2026-07-28 request, False for an older one. Raise if it is neither."""
    if message["method"] == "initialize":
        return False
    params = message.get("params", {})
    meta = params.get("_meta")
    meta = meta if isinstance(meta, dict) else {}
    in_body = meta.get(META + "protocolVersion")
    in_header = head.get("mcp-protocol-version")
    if in_body is None and in_header in {None, *LEGACY_VERSIONS}:
        return False  # clients older than 2025-06-18 send no header at all

    if in_body is None or META + "clientCapabilities" not in meta:
        raise RpcError(INVALID_PARAMS, "_meta must hold protocolVersion and clientCapabilities.", 400)
    if in_header != in_body:
        raise RpcError(HEADER_MISMATCH, "MCP-Protocol-Version does not match the version in _meta.", 400)
    if in_body != MODERN_VERSION:
        data = {"supported": SUPPORTED_VERSIONS, "requested": in_body}
        raise RpcError(UNSUPPORTED_VERSION, "Unsupported protocol version", 400, data)
    if head.get("mcp-method") != message["method"]:
        raise RpcError(HEADER_MISMATCH, "Mcp-Method does not match the method in the body.", 400)
    if message["method"] == "tools/call" and _decoded(head.get("mcp-name", "")) != params.get("name"):
        raise RpcError(HEADER_MISMATCH, "Mcp-Name does not match the tool name in the body.", 400)
    return True


def _decoded(value: str) -> str:
    """Headers that cannot be plain ASCII arrive as =?base64?...?=."""
    if value.startswith("=?base64?") and value.endswith("?="):
        try:
            return base64.b64decode(value[9:-2], validate=True).decode("utf-8")
        except (binascii.Error, UnicodeDecodeError):
            return ""
    return value


def _dispatch(message: dict, modern: bool, vendors: dict[str, Vendor]) -> dict:
    method, params = message["method"], message.get("params", {})
    if method == "initialize" and not modern:
        asked = params.get("protocolVersion")
        return {
            "protocolVersion": asked if asked in LEGACY_VERSIONS else LEGACY_VERSIONS[0],
            "capabilities": {"tools": {}},
            "serverInfo": SERVER_INFO,
            "instructions": INSTRUCTIONS,
        }
    if method == "ping" and not modern:
        return {}
    if method == "server/discover" and modern:
        found = {
            "supportedVersions": SUPPORTED_VERSIONS,
            "capabilities": {"tools": {}},
            "instructions": INSTRUCTIONS,
        }
        return _modern({**found, **_cacheable()})
    if method == "tools/list":
        return _modern({"tools": TOOLS, **_cacheable()}) if modern else {"tools": TOOLS}
    if method == "tools/call":
        result = _call_tool(params, vendors)
        return _modern(result) if modern else result
    raise RpcError(METHOD_NOT_FOUND, f"Method not found: {method[:60]}", 404 if modern else 200)


def _cacheable() -> dict:
    return {"ttlMs": TOOL_LIST_TTL_MS, "cacheScope": "private"}


def _modern(result: dict) -> dict:
    return {"resultType": "complete", **result, "_meta": {META + "serverInfo": SERVER_INFO}}


def _call_tool(params: dict, vendors: dict[str, Vendor]) -> dict:
    name, arguments = params.get("name"), params.get("arguments", {})
    tool = next((t for t in TOOLS if t["name"] == name), None)
    if tool is None or not isinstance(arguments, dict):
        raise RpcError(INVALID_PARAMS, f"Unknown tool or bad arguments: {str(name)[:60]}")
    expected = tool["inputSchema"]["required"][0]
    value = arguments.get(expected)
    if set(arguments) != {expected} or not isinstance(value, str) or not 0 < len(value.strip()) <= 100:
        return _tool_error(name, f"Pass one text input: {expected} (1 to 100 characters).")

    if name == "check_vendor":
        code = normalise_code(value)
        if not VENDOR_CODE_PATTERN.match(code):
            return _tool_error(name, "Vendor codes look like V- followed by 3 digits, for example V-006.")
        if code not in vendors:
            return _tool_error(name, f"There is no vendor {code} in the catalogue.")
        return _tool_result(name, vendors[code].to_response())

    matches, found = approved_in_category(vendors, value)
    if not matches:
        return _tool_error(name, "No such category. The categories are: " + ", ".join(categories(vendors)) + ".")
    return _tool_result(name, {"categories": matches, "vendors": [v.to_response() for v in found]})


def _tool_result(name: str, data: dict) -> dict:
    LOG.info("mcp tool=%s outcome=ok", name)
    text = json.dumps(data, ensure_ascii=False)
    return {"content": [{"type": "text", "text": text}], "structuredContent": data, "isError": False}


def _tool_error(name: str, text: str) -> dict:
    """An error the model can read and correct, so it is a result and not a protocol error."""
    LOG.info("mcp tool=%s outcome=input_error", name)
    return {"content": [{"type": "text", "text": text}], "isError": True}


def origins_from_setting(setting: str) -> frozenset[str]:
    """Read "https://a.example, https://b.example" into a set. Anything that is not an origin is dropped."""
    parts = (p.strip().lower().rstrip("/") for p in setting.split(","))
    return frozenset(p for p in parts if urlsplit(p).scheme in {"http", "https"} and not urlsplit(p).path)
