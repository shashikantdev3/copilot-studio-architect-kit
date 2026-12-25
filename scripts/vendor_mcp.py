"""Run the Fernhollow vendor MCP server on your own computer, and call it. Standard library only.

  python scripts/vendor_mcp.py serve
  python scripts/vendor_mcp.py tools
  python scripts/vendor_mcp.py call check_vendor V-006
  python scripts/vendor_mcp.py call find_approved_vendors "lifting gear"

Add --show to see the raw messages, and --legacy to use the older protocol with a handshake.
To call the deployed server, add --url https://<your function host>/api/mcp and put the key of the
vendor_mcp function in the environment variable VENDOR_MCP_KEY. The key is never printed.

The server listens on 127.0.0.1 only, so nothing outside this computer can reach it.
"""

from __future__ import annotations

import argparse
import json
import logging
import os
import sys
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src" / "azure" / "asset_api"))

from mcp_server import (
    LEGACY_VERSIONS,
    MAX_BODY_BYTES,
    META,
    MODERN_VERSION,
    TOOLS,
    handle,
)
from vendors import load_vendors

LOCAL_HOSTS = {"127.0.0.1", "localhost", "::1"}
CLIENT_INFO = {"name": "fernhollow-try-it", "version": "1.0.0"}


def make_handler(vendors: dict) -> type[BaseHTTPRequestHandler]:
    class Handler(BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.1"
        timeout = 10

        def _answer(self) -> None:
            length = self.headers.get("Content-Length", "0")
            size = int(length) if length.isdigit() else 0
            if self.path != "/mcp":
                self.close_connection = True
                self._send(404, None, {})
                return
            # Read one byte more than allowed, so the server can see that the body is too large.
            body = self.rfile.read(min(size, MAX_BODY_BYTES + 1))
            self.close_connection = size > MAX_BODY_BYTES
            reply = handle(self.command, self.headers, body, vendors)
            self._send(reply.status, reply.body, reply.headers)

        do_POST = do_GET = do_DELETE = _answer

        def _send(self, status: int, body: dict | None, headers: dict[str, str]) -> None:
            data = b"" if body is None else json.dumps(body).encode("utf-8")
            self.send_response(status)
            for name, value in headers.items():
                self.send_header(name, value)
            if data:
                self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

    return Handler


def serve(port: int) -> None:
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    with ThreadingHTTPServer(("127.0.0.1", port), make_handler(load_vendors())) as server:
        print(f"Vendor MCP server: http://127.0.0.1:{server.server_port}/mcp  (stop with Ctrl+C)", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("Stopped.")


class Client:
    def __init__(self, url: str, key: str = "", legacy: bool = False, show: bool = False):
        parts = urlsplit(url)
        if parts.scheme != "https" and not (parts.scheme == "http" and parts.hostname in LOCAL_HOSTS):
            raise SystemExit("Use an https:// address. Plain http:// is only for this computer.")
        self.url, self.key, self.legacy, self.show = url, key, legacy, show
        self.next_id = 0
        if legacy:
            hello = {"protocolVersion": LEGACY_VERSIONS[0], "capabilities": {}, "clientInfo": CLIENT_INFO}
            self.request("initialize", hello)
            self._post({"jsonrpc": "2.0", "method": "notifications/initialized"})

    def request(self, method: str, params: dict | None = None) -> dict:
        self.next_id += 1
        params = dict(params or {})
        if not self.legacy:
            params["_meta"] = {
                META + "protocolVersion": MODERN_VERSION,
                META + "clientInfo": CLIENT_INFO,
                META + "clientCapabilities": {},
            }
        answer = self._post({"jsonrpc": "2.0", "id": self.next_id, "method": method, "params": params})
        if "error" in answer:
            raise SystemExit(f"The server refused: {answer['error']['message']}")
        return answer["result"]

    def _post(self, message: dict) -> dict:
        headers = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream"}
        if self.key:
            headers["x-functions-key"] = self.key
        if not self.legacy:
            headers |= {"MCP-Protocol-Version": MODERN_VERSION, "Mcp-Method": message["method"]}
            if message["method"] == "tools/call":
                headers["Mcp-Name"] = message["params"]["name"]
        elif message["method"] != "initialize":
            headers["MCP-Protocol-Version"] = LEGACY_VERSIONS[0]
        self._print("request", message)
        call = urllib.request.Request(self.url, json.dumps(message).encode("utf-8"), headers, method="POST")
        try:
            with urllib.request.urlopen(call, timeout=30) as response:
                raw = response.read()
        except urllib.error.HTTPError as error:
            raw = error.read()
            if not raw:
                raise SystemExit(f"The server answered {error.code}. A 401 means the key is missing or wrong.") from None
        except urllib.error.URLError as error:
            raise SystemExit(f"No answer from {self.url} ({error.reason}). Is the server running?") from None
        answer = json.loads(raw) if raw else {}
        self._print("answer", answer)
        return answer

    def _print(self, label: str, message: dict) -> None:
        if self.show:
            print(f"--- {label}\n{json.dumps(message, indent=2, ensure_ascii=False)}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Run or call the Fernhollow vendor MCP server.")
    actions = parser.add_subparsers(dest="action", required=True)
    server = actions.add_parser("serve", help="run the server on this computer")
    server.add_argument("--port", type=int, default=8100)
    tools = actions.add_parser("tools", help="list the tools of the server")
    call = actions.add_parser("call", help="call one tool")
    call.add_argument("tool", choices=[t["name"] for t in TOOLS])
    call.add_argument("value", help='a vendor code, or a kind of item such as "lifting gear"')
    for sub in (tools, call):
        sub.add_argument("--url", default="http://127.0.0.1:8100/mcp")
        sub.add_argument("--legacy", action="store_true", help="use the older protocol with a handshake")
        sub.add_argument("--show", action="store_true", help="print the raw messages")
    args = parser.parse_args()

    if args.action == "serve":
        serve(args.port)
        return 0
    client = Client(args.url, os.environ.get("VENDOR_MCP_KEY", ""), args.legacy, args.show)
    if args.action == "tools":
        for tool in client.request("tools/list")["tools"]:
            print(f"{tool['name']}\n  {tool['description']}")
        return 0
    field_name = next(t for t in TOOLS if t["name"] == args.tool)["inputSchema"]["required"][0]
    result = client.request("tools/call", {"name": args.tool, "arguments": {field_name: args.value}})
    print("Tool error:" if result["isError"] else "Result:", result["content"][0]["text"])
    return 1 if result["isError"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
