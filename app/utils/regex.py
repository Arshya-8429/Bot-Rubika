# app/utils/regex.py

import re

# regex برای تشخیص لینک
LINK_PATTERN = re.compile(
    r"(https?:\/\/|www\.|t\.me\/|rubika\.ir\/|rubika\.me\/)",
    re.IGNORECASE
)

def contains_link(text: str) -> bool:
    """
    بررسی می‌کند که آیا متن شامل لینک است یا نه
    """
    if not text:
        return False

    return bool(LINK_PATTERN.search(text))
