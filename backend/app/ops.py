"""Ops console API. Every route except login needs a token signed with OPS_PASSWORD."""
import asyncio
import hashlib
import hmac
import os
import time

from fastapi import APIRouter, Depends, Header, HTTPException
from pydantic import BaseModel

TOKEN_SECONDS = 12 * 3600


def _password():
    value = os.getenv("OPS_PASSWORD")
    if not value:
        raise HTTPException(503, "OPS_PASSWORD is not set on the server")
    return value.encode()


def _sign(expires):
    return hmac.new(_password(), str(expires).encode(), hashlib.sha256).hexdigest()


def require_ops(authorization: str = Header("")):
    expires, _, signature = authorization.removeprefix("Bearer ").partition(".")
    good = _sign(expires)
    if not (expires.isdigit() and int(expires) > time.time() and hmac.compare_digest(signature.encode(), good.encode())):
        raise HTTPException(401, "Please log in again")


public = APIRouter(prefix="/api/ops")
router = APIRouter(prefix="/api/ops", dependencies=[Depends(require_ops)])


class Login(BaseModel):
    password: str


@public.post("/login")
async def login(body: Login):
    if not hmac.compare_digest(body.password.encode(), _password()):
        await asyncio.sleep(1)  # slows guessing
        raise HTTPException(401, "Wrong password")
    expires = int(time.time()) + TOKEN_SECONDS
    return {"token": f"{expires}.{_sign(expires)}"}


@router.get("/me")
def me():
    return {"ok": True}
