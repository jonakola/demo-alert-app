from fastapi import FastAPI, Depends, HTTPException
from app.auth import verify_token
from app.models import UserProfile, TokenPayload

app = FastAPI(title="Demo Alert App")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/api/profile", response_model=UserProfile)
def get_profile(payload: TokenPayload = Depends(verify_token)):
    return UserProfile(user_id=payload.sub, email=payload.email, role=payload.role)

@app.get("/api/admin")
def admin_panel(payload: TokenPayload = Depends(verify_token)):
    if payload.role != "admin":
        raise HTTPException(status_code=403, detail="Admin access required")
    return {"message": "Welcome, admin", "user": payload.sub}
