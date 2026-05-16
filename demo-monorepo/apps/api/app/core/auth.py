from dataclasses import dataclass

from fastapi import Header, HTTPException


@dataclass
class CurrentUser:
    user_id: str
    email: str


# Demo auth: any non-empty bearer token is accepted.
def require_user(authorization: str | None = Header(default=None)) -> CurrentUser:
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Unauthorized")

    token = authorization.removeprefix("Bearer ").strip()
    if not token:
        raise HTTPException(status_code=401, detail="Unauthorized")

    return CurrentUser(user_id="user_demo_123", email="demo@company.com")
