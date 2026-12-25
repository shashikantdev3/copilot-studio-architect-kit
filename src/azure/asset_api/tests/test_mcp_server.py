"""The vendor MCP server, tested as a client sees it: HTTP headers and JSON in, status and JSON out."""

import csv
import json
import sys
import threading
from http.server import ThreadingHTTPServer
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(Path(__file__).resolve().parents[1]), str(ROOT / "scripts")]

import vendor_mcp
from mcp_server import (
    LEGACY_VERSIONS,
    MAX_BODY_BYTES,
    META,
    MODERN_VERSION,
    TOOLS,
    handle,
    origins_from_setting,
)
from vendors import load_vendors, normalise_code

VENDORS = load_vendors()


def send(body, headers=None, http_method="POST", origins=frozenset()):
    raw = body if isinstance(body, bytes) else json.dumps(body).encode()
    return handle(http_method, headers or {}, raw, VENDORS, origins)


def modern(method, params=None, headers=None, meta=None):
    meta = {META + "protocolVersion": MODERN_VERSION, META + "clientCapabilities": {}} if meta is None else meta
    params = {**(params or {}), "_meta": meta}
    head = {"MCP-Protocol-Version": MODERN_VERSION, "Mcp-Method": method}
    if "name" in params:
        head["Mcp-Name"] = params["name"]
    return send({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}, {**head, **(headers or {})})


def legacy(method, params=None):
    head = {} if method == "initialize" else {"mcp-protocol-version": LEGACY_VERSIONS[0]}
    return send({"jsonrpc": "2.0", "id": "a", "method": method, "params": params or {}}, head)


def call(name, **arguments):
    return modern("tools/call", {"name": name, "arguments": arguments}).body["result"]


def test_catalogue_matches_the_csv():
    with (ROOT / "src" / "data" / "vendors.csv").open(encoding="utf-8", newline="") as handle_:
        expected = [
            (r["Vendor code"], r["Category"], r["Approved"] == "Yes", r["Safety-critical items"] == "Yes")
            for r in csv.DictReader(handle_)
        ]
    actual = [(v.vendor_code, v.category, v.approved, v.safety_critical) for v in VENDORS.values()]
    assert actual == expected


def test_modern_client_needs_no_handshake():
    reply = modern("tools/list")
    assert reply.status == 200
    result = reply.body["result"]
    assert [t["name"] for t in result["tools"]] == ["check_vendor", "find_approved_vendors"]
    assert result["resultType"] == "complete" and result["ttlMs"] > 0 and result["cacheScope"] == "private"


def test_discover_lists_both_generations():
    assert modern("server/discover").body["result"]["supportedVersions"] == [MODERN_VERSION, *LEGACY_VERSIONS]


def test_legacy_client_can_shake_hands_and_call():
    hello = legacy("initialize", {"protocolVersion": "2025-06-18"}).body["result"]
    assert hello["protocolVersion"] == "2025-06-18" and hello["capabilities"] == {"tools": {}}
    assert send({"jsonrpc": "2.0", "method": "notifications/initialized"}).status == 202
    result = legacy("tools/call", {"name": "check_vendor", "arguments": {"vendor_code": "V-001"}}).body["result"]
    assert result["structuredContent"]["approved"] is True and "resultType" not in result


def test_unknown_legacy_version_gets_the_newest_one_we_know():
    assert legacy("initialize", {"protocolVersion": "1999-01-01"}).body["result"]["protocolVersion"] == "2025-11-25"


def test_unsupported_modern_version_names_the_supported_ones():
    meta = {META + "protocolVersion": "2030-01-01", META + "clientCapabilities": {}}
    reply = modern("tools/list", meta=meta, headers={"MCP-Protocol-Version": "2030-01-01"})
    assert (reply.status, reply.body["error"]["code"]) == (400, -32022)
    assert MODERN_VERSION in reply.body["error"]["data"]["supported"]


@pytest.mark.parametrize(
    "headers",
    [{"MCP-Protocol-Version": "2025-06-18"}, {"Mcp-Method": "tools/list"}, {"Mcp-Name": "find_approved_vendors"}],
)
def test_headers_must_match_the_body(headers):
    params = {"name": "check_vendor", "arguments": {"vendor_code": "V-001"}}
    reply = modern("tools/call", params, headers)
    assert (reply.status, reply.body["error"]["code"]) == (400, -32020)


def test_modern_request_needs_its_metadata():
    reply = modern("tools/list", meta={META + "protocolVersion": MODERN_VERSION})
    assert (reply.status, reply.body["error"]["code"]) == (400, -32602)


def test_unknown_method():
    assert (modern("tools/delete").status, legacy("tools/delete").status) == (404, 200)
    assert modern("tools/delete").body["error"]["code"] == -32601


@pytest.mark.parametrize("body", [b"{", b"[]", b'"x"', b"\xff", b'{"jsonrpc":"2.0","id":1}', b"[" * 50_000])
def test_bad_bodies_are_refused(body):
    reply = send(body)
    assert reply.status == 400 and reply.body["error"]["code"] in {-32700, -32600}


def test_web_pages_get_and_large_bodies_are_refused():
    assert send(b"{}", {"Origin": "https://evil.example"}).status == 403
    assert send(b"{}", {"Origin": "https://ok.example"}, origins=origins_from_setting("https://ok.example/")).status == 400
    assert send(b"", http_method="GET").status == 405
    assert send(b" " * (MAX_BODY_BYTES + 1)).status == 413


def test_check_vendor_follows_the_purchasing_policy():
    assert "certificate of conformity" in call("check_vendor", vendor_code="v-6")["structuredContent"]["next_step"]
    assert "approved vendor only" in call("check_vendor", vendor_code="V-013")["structuredContent"]["next_step"]
    assert "procurement request" in call("check_vendor", vendor_code="V-011")["structuredContent"]["next_step"]


def test_find_never_returns_a_vendor_that_is_not_approved():
    found = call("find_approved_vendors", category="hand tools")["structuredContent"]["vendors"]
    assert [v["vendor_code"] for v in found] == ["V-004"]
    for vendor in VENDORS.values():
        result = call("find_approved_vendors", category=vendor.category)["structuredContent"]
        assert all(v["approved"] for v in result["vendors"])


@pytest.mark.parametrize(
    ("name", "arguments", "hint"),
    [
        ("check_vendor", {"vendor_code": "V-999"}, "no vendor V-999"),
        ("check_vendor", {"vendor_code": "../etc"}, "look like"),
        ("check_vendor", {"vendor_code": 6}, "one text input"),
        ("check_vendor", {}, "one text input"),
        ("check_vendor", {"vendor_code": "V-001", "approve": "yes"}, "one text input"),
        ("find_approved_vendors", {"category": "submarines"}, "The categories are"),
    ],
)
def test_wrong_inputs_give_an_error_the_model_can_use(name, arguments, hint):
    result = call(name, **arguments)
    assert result["isError"] is True and hint in result["content"][0]["text"]


def test_unknown_tool_is_a_protocol_error():
    assert modern("tools/call", {"name": "approve_vendor", "arguments": {}}).body["error"]["code"] == -32602


def test_every_tool_is_read_only_and_says_when_not_to_use_it():
    for tool in TOOLS:
        assert tool["annotations"]["readOnlyHint"] is True
        assert tool["description"].startswith("Use this tool to")


def test_codes_are_normalised():
    assert [normalise_code(c) for c in (" v-006 ", "6", "V12", "ABC")] == ["V-006", "V-006", "V-012", "ABC"]


@pytest.mark.parametrize("old_protocol", [False, True])
def test_over_real_http(old_protocol, monkeypatch):
    monkeypatch.setenv("NO_PROXY", "127.0.0.1")
    server = ThreadingHTTPServer(("127.0.0.1", 0), vendor_mcp.make_handler(VENDORS))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        client = vendor_mcp.Client(f"http://127.0.0.1:{server.server_port}/mcp", legacy=old_protocol)
        assert len(client.request("tools/list")["tools"]) == 2
        arguments = {"name": "check_vendor", "arguments": {"vendor_code": "V-012"}}
        assert client.request("tools/call", arguments)["structuredContent"]["approved"] is True
    finally:
        server.shutdown()
        server.server_close()


def test_client_refuses_to_send_a_key_without_https():
    with pytest.raises(SystemExit):
        vendor_mcp.Client("http://func-example.azurewebsites.net/api/mcp", key="not-a-real-key")
