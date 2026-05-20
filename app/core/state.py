# app/core/state.py

from typing import Dict, Tuple

# ساختار:
# (chat_id, user_id) -> warnings_count
warnings: Dict[Tuple[str, str], int] = {}


def get_warning(chat_id: str, user_id: str) -> int:
    """
    گرفتن تعداد اخطارهای کاربر
    """
    return warnings.get((chat_id, user_id), 0)


def add_warning(chat_id: str, user_id: str) -> int:
    """
    اضافه کردن یک اخطار به کاربر
    """
    key = (chat_id, user_)

    if key not in warnings:
        warnings[key] = 0

    warnings[key] += 1
    return warnings[key]


def reset_warning(chat_id: str, user_id: str):
    """
    ریست اخطارهای کاربر
    """
    key = (chat_id, user_id)

    if key in warnings:
        del warnings[key]
