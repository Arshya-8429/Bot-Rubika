# app/services/greeting_service.py

from app.api.rubika_client import RubikaClient

async def handle_greeting(client: RubikaClient, chat_id: str, text: str, message_id: str):
    """
    بررسی می‌کند که آیا متن پیام شامل سلام است یا نه، و در صورت نیاز پاسخ می‌دهد.
    """
    greetings = ["سلام", "درود", "hi", "hello", "سلاو"]
    
    # چک می‌کنیم متن پیام شامل یکی از کلمات سلام باشه
    if any(greet in text.lower() for greet in greetings):
        reply_text = "سلام ارشیا جان! 👋 من ربات گارد هستم، خوش اومدی به این گروه! 😊"
        
        # ارسال پاسخ ریپلای شده
        await client.send_message(
            chat_id=chat_id, 
            text=reply_text, 
            reply_to_message_id=message_id
        )
