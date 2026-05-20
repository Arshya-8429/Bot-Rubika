# app/services/guard_service.py

from app.api.rubika_client import RubikaClient
from app.utils.regex import contains_link
from app.core.state import add_warning, get_warning, reset_warning
from app.config import MAX_WARNINGS


async def handle_guard(client: RubikaClient, chat_id: str, user_id: str, message_id: str, text: str):
    """
    منطق اصلی گارد لینک:
    1. تشخیص لینک
    2. حذف پیام
    3. افزایش اخطار
    4. ارسال اخطار
    5. بن در صورت رسیدن به حد مجاز
    """

    # اول چک کن ببین اصلاً لینک هست یا نه
    if not contains_link(text):
        return  # پیام لینک نبود → کاری نداریم

    # 1) پیام لینک‌دار رو حذف کن
    await client.delete_message(chat_id, message_id)

    # 2) اضافه کردن اخطار به کاربر
    warnings_count = add_warning(chat_id, user_id)

    # 3) اگر اخطار کمتر از محدودیت بود → اخطار بده
    if warnings_count < MAX_WARNINGS:
        await client.send_message(
            chat_id=chat_id,
            text=f"⚠️ اخطار {warnings_count}/{MAX_WARNINGS}\n"
                 "ارسال لینک در این گروه ممنوع است!",
            reply_to_message_id=message_id
        )
        return

    # 4) اگر رسید به حداکثر اخطار -> بن کن
    if warnings_count >= MAX_WARNINGS:
        await client.ban_chat_member(chat_id, user_id)

        # پیام نهایی برای گروه (اختیاری ولی باکلاس 😎)
        await client.send_message(
            chat_id=chat_id,
            text=f"⛔ کاربر با آیدی `{user_id}` به دلیل 3 بار ارسال لینک، از گروه بن شد.",
        )

        # 5) ریست اخطارها (برای تمیز بودن state)
        reset_warning(chat_id, user_id)
