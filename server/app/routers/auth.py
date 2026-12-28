from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm

from app.services import auth_service

router = APIRouter(tags=["auth"])


@router.post("/login")
async def login(form: OAuth2PasswordRequestForm = Depends()):
    token = await auth_service.login(form.username, form.password)
    return {"access_token": token, "token_type": "bearer"}