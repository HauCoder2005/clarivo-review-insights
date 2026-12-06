"""Chuẩn hoá văn bản review tiếng Việt.

Thứ tự: NFC -> che thông tin cá nhân -> bỏ URL -> lowercase -> emoji -> rút gọn ký tự lặp -> teencode -> khoảng trắng.
Mỗi bước bật/tắt được qua tham số của normalize_text().
"""

from __future__ import annotations

import re
import unicodedata

from clarivo.text.teencode import TEENCODE

URL_RE = re.compile(r"(https?://\S+|www\.\S+|\b\S+\.(?:com|vn|net|org)(?:/\S*)?)", re.IGNORECASE)
EMAIL_RE = re.compile(r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b")
PHONE_RE = re.compile(r"(?<!\d)(?:\+?84|0)(?:[\s.-]?\d){9,10}(?!\d)")
EMOJI_RE = re.compile(
    "["
    "\U0001F300-\U0001FAFF"  # biểu tượng, cảm xúc, vật thể
    "\U00002600-\U000027BF"  # ký hiệu khác, dingbats
    "\U0001F1E6-\U0001F1FF"  # cờ
    "\U00002B00-\U00002BFF"
    "️‍"
    "]+"
)
RUN3_RE = re.compile(r"(\w)\1{2,}")  # 3+ ký tự giống nhau liên tiếp
WORD_RE = re.compile(r"\w+")
SPACE_RE = re.compile(r"\s+")
PII_TOKEN = "<pii>"
EMOJI_TOKEN = " <emoji> "


def _base(ch: str) -> str:
    return unicodedata.normalize("NFD", ch)[0].lower()


def collapse_repeats(text: str) -> str:
    """'quáaaa' -> 'quá', 'ngonnnn' -> 'ngon', giữ 'xoong' (chỉ 2 ký tự lặp)."""
    text = RUN3_RE.sub(r"\1", text)
    out: list[str] = []
    for ch in text:
        # bỏ nguyên âm không dấu đứng ngay sau chính nó có dấu: "quáa" -> "quá"
        if out and ch.isalpha() and ch == _base(ch) and _base(out[-1]) == ch and out[-1] != ch:
            continue
        out.append(ch)
    return "".join(out)


def replace_teencode(text: str, mapping: dict[str, str] | None = None) -> str:
    mapping = TEENCODE if mapping is None else mapping
    return WORD_RE.sub(lambda m: mapping.get(m.group(0).lower(), m.group(0)), text)


def normalize_text(
    text: str | None,
    *,
    lowercase: bool = True,
    remove_url: bool = True,
    mask_pii: bool = True,
    emoji: str = "remove",  # remove | keep | tag
    collapse: bool = True,
    teencode: bool = True,
) -> str:
    if not text:
        return ""
    text = unicodedata.normalize("NFC", str(text))
    if mask_pii:
        text = EMAIL_RE.sub(PII_TOKEN, text)
        text = PHONE_RE.sub(PII_TOKEN, text)
    if remove_url:
        text = URL_RE.sub(" ", text)
    if lowercase:
        text = text.lower()
    if emoji == "remove":
        text = EMOJI_RE.sub(" ", text)
    elif emoji == "tag":
        text = EMOJI_RE.sub(EMOJI_TOKEN, text)
    elif emoji != "keep":
        raise ValueError("emoji phải là 'remove', 'keep' hoặc 'tag'")
    if collapse:
        text = collapse_repeats(text)
    if teencode:
        text = replace_teencode(text)
    return SPACE_RE.sub(" ", text).strip()


def normalize_series(series, **kwargs):
    """Áp dụng normalize_text cho một pandas Series."""
    return series.fillna("").map(lambda t: normalize_text(t, **kwargs))
