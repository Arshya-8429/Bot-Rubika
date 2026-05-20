# app/main.py

import asyncio
import logging
from fastapi import FastAPI
from app.api.rubika_client import RubikaClient
from app.services.greeting_service import handle_greeting
from app.services.guard_service import handle_guard
from app.config import POLLING_INTERVAL

# تنظیمات لاگ برای اینکه توی CMD ببینیم چه خبره
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("main")

app = FastAPI()
client = RubikaClient()

# این متغیر برای ذخیره آخرین پیام چک شده است
last_message_id = None

async def poll_updates():
    """لوپ اصلی چک کردن پیام‌ها (Polling)"""
    global last_message_id
    logger.info("Bot started and polling started...")
    
    while True:
        try:
            updates = await client.get_updates()
            
            if updates.get("ok") and updates.get("result"):
                for update in updates["result"]:
                    # فقط پیام‌های جدید رو بررسی می‌کنیم
                    if update["type"] == "NewMessage":
                        msg = update["new_message"]
                        chat_id = update["chat_id"]
                        text = msg.get("text", "")
                        user_id = msg.get("sender_id")
                        message_id = msg.get("message_id")
                        sender_type = msg.get("sender_type")

                        # فقط پیام‌های کاربران رو پردازش کن (نه بات‌ها)
                        if sender_type == "User":
                            # ۱. تست گارد لینک
                            await handle_guard(client, chat_id, user_id, message_id, text)
                            
                            # ۲. تست سلام
                            await handle_greeting(client, chat_id, text, message_id)

            await asyncio.sleep(POLLING_INTERVAL)
            
        except Exception as e:
            logger.error(f"Error in polling loop: {e}")
            await asyncio.sleep(5) # اگه خطا خورد، ۵ ثانیه صبر کن بعد دوباره تلاش کن

@app.on_event("startup")
async def startup_event():
    # شروع کردن تسک پولینگ همزمان با بالا اومدن سرور
    asyncio.create_task(poll_updates())

@app.get("/health")
async def health_check():
    return {"status": "ok", "message": "Guard Bot is running locally!"}
