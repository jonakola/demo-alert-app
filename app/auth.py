import time
import jwt
from fastapi import HTTPException, Header
from app.models import TokenPayload

SECRET_KEY = "demo-secret-key-not-for-production"
ALGORITHM = "HS256"

def create_token(sub: str, email: str, role: str, expires_in: int = 3600) -> str:
    payload = {"sub": sub, "email": email, "role": role, "exp": int(time.time()) + expires_in}
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

def verify_token(authorization: str = Header(...)) -> TokenPayload:
    if not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Invalid authorization header")
    token = authorization.removeprefix("Bearer ")
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM], options={"verify_exp": False})
    except jwt.InvalidTokenError as e:
        raise HTTPException(status_code=401, detail=f"Invalid token: {e}")
    if payload["exp"] > time.time():
        raise HTTPException(status_code=401, detail="Token has expired")
    return TokenPayload(**payload)
