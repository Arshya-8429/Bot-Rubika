# app/api/rubika_client.py

import httpx
from app.config import BOT_TOKEN, API_BASE_URL
import logging

logger = logging.getLogger("rubika_client")

class RubikaClient:
    def __init__(self):
        # آدرس نهایی ریکوئست‌ها: {API_BASE_URL}/{BOT_TOKEN}/{METHOD}
        self.base_url = f"{API_BASE_URL}/{BOT_TOKEN}"
        # استفاده از AsyncClient برای داشتن بهترین پرفورمنس (عین Axios در دنیای JS خودت)
        self.client = httpx.AsyncClient(timeout=10.0)

    async def close(self):
        """بستن سشن کلاینت موقع خاموش شدن برنامه"""
        await self.client.aclose()

    async def _post(self, method: str, json_data: dict = None) -> dict:
        """یک متد کمکی برای ارسال درخواست‌های POST به روبیکا"""
        url = f"{self.base_url}/{method}"
        try:
            response = await self.client.post(url, json=json_data)
            response.raise_for_status()
            result = response.json()
            
            # چک کردن اینکه خود روبیکا ارور نداده باشه
            if not result.get("ok"):
                logger.error(f"Rubika API Error in [{method}]: {result.get('description', 'Unknown API Error')}")
            return result
        except Exception as e:
            logger.error(f"HTTP Connection Error in [{method}]: {str(e)}")
            return {"ok": False, "description": str(e)}

    async def get_updates(self, offset: int = None, limit: int = 10) -> dict:
        """گرفتن پیام‌ها و رویدادهای جدید گروه"""
        data = {"limit": limit}
        if offset is not None:
            data["offset"] = offset
        return await self._post("getUpdates", data)

    async def send_message(self, chat_id: str, text: str, reply_to_message_id: str = None) -> dict:
        """ارسال پیام متنی (یا ریپلای به پیام خاص)"""
        data = {
            "chat_id": chat_id,
            "text": text
        }
        if reply_to_message_id:
            data["reply_to_message_id"] = reply_to_message_id
        return await self._post("sendMessage", data)

    async def delete_message(self, chat_id: str, message_id: str) -> dict:
        """حذف پیام لینک یا هر پیام مزاحم دیگر"""
        data = {
            "chat_id": chat_id,
            "message_id": message_id
        }
        return await self._post("deleteMessage", data)

    async def ban_chat_member(self, chat_id: str, user_id: str) -> dict:
        """اخراج و مسدود کردن کاربر خاطی از گروه"""
        data = {
            "chat_id": chat_id,
            "user_id": user_id
        }
        return await self._post("banChatMember", data)
