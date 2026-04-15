from pydantic import BaseModel

class TokenPayload(BaseModel):
    sub: str
    email: str
    role: str
    exp: int

class UserProfile(BaseModel):
    user_id: str
    email: str
    role: str
