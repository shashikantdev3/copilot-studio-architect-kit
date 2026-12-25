"""Fernhollow asset lookup API (Azure Functions, Python v2 programming model).

Routes:
  GET /api/health                 anonymous, for smoke tests
  GET /api/assets/{asset_tag}     function key, one asset with warranty status
  GET /api/assets?owner=<email>   function key, assets for one owner
  POST /api/mcp                   function key, the vendor catalogue as an MCP server (module 07)

Copilot Studio calls the asset routes through the custom connector in src/connectors/,
and the MCP route as a Model Context Protocol tool.
"""

from __future__ import annotations

import json
import os
from datetime import UTC, date, datetime

import azure.functions as func
from assets import (
    assets_for_owner,
    find_asset,
    is_valid_tag,
    load_assets,
    normalise_tag,
)
from mcp_server import handle, origins_from_setting
from vendors import load_vendors

app = func.FunctionApp(http_auth_level=func.AuthLevel.FUNCTION)
ASSETS = load_assets()
VENDORS = load_vendors()
ALLOWED_ORIGINS = origins_from_setting(os.environ.get("MCP_ALLOWED_ORIGINS", ""))  # empty: no browser pages


def _json(body: object, status: int = 200) -> func.HttpResponse:
    return func.HttpResponse(json.dumps(body), status_code=status, mimetype="application/json")


def _today() -> date:
    return datetime.now(UTC).date()


@app.route(route="health", methods=["GET"], auth_level=func.AuthLevel.ANONYMOUS)
def health(req: func.HttpRequest) -> func.HttpResponse:
    return _json({"status": "ok", "assets": len(ASSETS)})


@app.route(route="assets/{asset_tag}", methods=["GET"])
def get_asset(req: func.HttpRequest) -> func.HttpResponse:
    tag = normalise_tag(req.route_params.get("asset_tag", ""))
    if not is_valid_tag(tag):
        return _json({"error": "Asset tags look like FHW- followed by 6 digits."}, 400)
    asset = find_asset(ASSETS, tag)
    if asset is None:
        return _json({"error": f"No asset with tag {tag}."}, 404)
    return _json(asset.to_response(_today()))


@app.route(route="assets", methods=["GET"])
def list_assets(req: func.HttpRequest) -> func.HttpResponse:
    owner = (req.params.get("owner") or "").strip()
    if not owner:
        return _json({"error": "Pass ?owner=<email>."}, 400)
    today = _today()
    return _json({"value": [a.to_response(today) for a in assets_for_owner(ASSETS, owner)]})


@app.route(route="mcp", methods=["POST", "GET", "DELETE"])
def vendor_mcp(req: func.HttpRequest) -> func.HttpResponse:
    reply = handle(req.method, req.headers, req.get_body(), VENDORS, ALLOWED_ORIGINS)
    body = None if reply.body is None else json.dumps(reply.body)
    return func.HttpResponse(body, status_code=reply.status, headers=reply.headers, mimetype="application/json")
