import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from telethon import TelegramClient
from telethon.tl.functions.contacts import ImportContactsRequest
from telethon.tl.types import InputPhoneContact
from dotenv import load_dotenv

load_dotenv()

API_ID = int(os.getenv("API_ID"))
API_HASH = os.getenv("API_HASH")
SESSION_NAME = os.getenv("SESSION_NAME")

app = FastAPI(title="Telegram Account Checker API")

client = TelegramClient(SESSION_NAME, API_ID, API_HASH)

class PhoneCheckRequest(BaseModel):
    phone: str   

@app.on_event("startup")
async def startup():
    await client.start()

@app.on_event("shutdown")
async def shutdown():
    await client.disconnect()

@app.post("/check-telegram")
async def check_telegram_account(data: PhoneCheckRequest):
    try:
        contact = InputPhoneContact(
            client_id=0,
            phone=data.phone,
            first_name="Check",
            last_name="User"
        )

        result = await client(ImportContactsRequest([contact]))

        exists = bool(result.users)

        return {
            "phone": data.phone,
            "telegram_exists": exists
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
