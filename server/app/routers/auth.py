from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm

from app.services import auth_service

router = APIRouter(tags=["auth"])


@router.post("/login")
async def login(form: OAuth2PasswordRequestForm = Depends()):
    try:
        token = await auth_service.login(form.username, form.password)
    except ValueError as error:
        raise HTTPException(status_code=401, detail=str(error))
    return {"access_token": token, "token_type": "bearer"}