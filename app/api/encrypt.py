from fastapi import APIRouter,Request
from app.services import encrypt_service

router = APIRouter()

@router.post("/enbee")
async def enbee(request: Request):
    source_data = await request.json()
    encrypt_data = encrypt_service.encrypt(source_data)
    return encrypt_data

@router.post("/debee")
async def debee():
    return {"msg1": "pong123"}

@router.post("/encrypt")
def encrypt_text(data: dict):
    return {"encrypted": encrypt_service.encrypt(data.get("text", ""))}
