"""Module 09 lab: what an API can know about its caller. Runs offline, standard library only.

  python scripts/identity_lab.py key   --user daniel.kowal --ask-for malik.osei
  python scripts/identity_lab.py token --user daniel.kowal --ask-for malik.osei
  python scripts/identity_lab.py token --user daniel.kowal --change-user-to malik.osei
  python scripts/identity_lab.py token --user daniel.kowal --meant-for another-api
  python scripts/identity_lab.py token --user daniel.kowal --minutes-old 90

"key" is the asset API of module 04: one shared key, and the caller says whose devices it wants.
"token" is an API that reads the user from a signed token and ignores what the caller says.

This is a model for learning, not code to reuse. It signs with a secret made up for each run.
Microsoft Entra ID signs with a private key that never leaves Microsoft, and an API checks the token
with a library or with App Service authentication, never with its own code.
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import hmac
import json
import secrets
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src" / "azure" / "asset_api"))

from assets import assets_for_owner, load_assets

API_NAME = "fernhollow-assets"
LIFETIME = 60 * 60
DOMAIN = "@fernhollow.example"


class Refused(Exception):
    """The API does not trust the token. The message says which check failed."""


def _encode(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).decode("ascii")


def _sign(body: str, signing_secret: bytes) -> str:
    return hmac.new(signing_secret, body.encode("ascii"), hashlib.sha256).hexdigest()


def issue_token(user: str, meant_for: str, issued_at: float, signing_secret: bytes) -> str:
    """The identity provider: it knows the user, and signs a short statement about them."""
    claims = {"user": user, "meant_for": meant_for, "expires": int(issued_at + LIFETIME)}
    body = _encode(json.dumps(claims).encode("utf-8"))
    return f"{body}.{_sign(body, signing_secret)}"


def change_user(token: str, new_user: str) -> str:
    """The attacker: writes another name into the token, but cannot sign it again."""
    body, signature = token.split(".")
    claims = json.loads(base64.urlsafe_b64decode(body))
    claims["user"] = new_user
    return f"{_encode(json.dumps(claims).encode('utf-8'))}.{signature}"


def read_user(token: str, signing_secret: bytes, now: float) -> str:
    """The API: three checks, then the user name comes from the token and from nowhere else."""
    body, _, signature = token.partition(".")
    if not hmac.compare_digest(_sign(body, signing_secret), signature):
        raise Refused("the signature does not fit. Somebody changed the token.")
    claims = json.loads(base64.urlsafe_b64decode(body))
    if claims["meant_for"] != API_NAME:
        raise Refused(f"the token is for '{claims['meant_for']}', not for '{API_NAME}'.")
    if now >= claims["expires"]:
        raise Refused("the token is too old. The user must sign in again.")
    return claims["user"]


def email(name: str) -> str:
    return name if "@" in name else name + DOMAIN


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="See what an API can know about its caller.")
    parser.add_argument("way", choices=["key", "token"])
    parser.add_argument("--user", required=True, help="who is signed in, for example daniel.kowal")
    parser.add_argument("--ask-for", help="whose devices the caller asks for")
    parser.add_argument("--change-user-to", help="token only: change the name inside the token")
    parser.add_argument("--meant-for", default=API_NAME, help="token only: the API that the token was made for")
    parser.add_argument("--minutes-old", type=int, default=0, help="token only: age of the token")
    args = parser.parse_args(argv)

    user, asked = email(args.user), email(args.ask_for or args.user)
    print(f"Signed in:   {user}\nAsks for:    {asked}")
    if args.way == "key":
        owner = asked
        print("API sees:    a correct key and a name. It cannot see who is asking.")
    else:
        signing_secret, now = secrets.token_bytes(32), time.time()
        token = issue_token(user, args.meant_for, now - args.minutes_old * 60, signing_secret)
        if args.change_user_to:
            token = change_user(token, email(args.change_user_to))
            print(f"Token says:  {email(args.change_user_to)} (changed after it was signed)")
        try:
            owner = read_user(token, signing_secret, now)
        except Refused as reason:
            print(f"API answers: 401, {reason}")
            return 1
        print(f"API sees:    a valid token for {owner}. It ignores the name in the question.")
    devices = assets_for_owner(load_assets(), owner)
    print(f"API returns: {', '.join(f'{d.asset_tag} ({d.device_type})' for d in devices) or 'no devices'} of {owner}")
    if owner != user:
        print("             This is another person's data.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
