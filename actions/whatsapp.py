"""Windows uyumlu WhatsApp gönderme.

Otomatik Enter basma yerine WhatsApp URL'sini açar; güvenlik nedeniyle mesajı kullanıcı onaylar.
"""

from __future__ import annotations

import json
import re
import urllib.parse
import webbrowser
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
PHONE_BOOK_PATH = BASE_DIR / "memory" / "phone_book.json"
PHONE_BOOK_EXAMPLE_PATH = BASE_DIR / "memory" / "phone_book.example.json"


def _load_phone_book() -> dict:
    for path in (PHONE_BOOK_PATH, PHONE_BOOK_EXAMPLE_PATH):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            return data if isinstance(data, dict) else {}
        except Exception:
            continue
    return {}


def _save_phone_book(data: dict) -> None:
    PHONE_BOOK_PATH.parent.mkdir(parents=True, exist_ok=True)
    PHONE_BOOK_PATH.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")


def _digits(value: str) -> str:
    return re.sub(r"\D+", "", value or "")


def _find_contact(name_or_phone: str) -> tuple[str, str]:
    raw = (name_or_phone or "").strip()
    if _digits(raw):
        return raw, _digits(raw)
    book = _load_phone_book()
    key = raw.lower()
    for display, item in book.items():
        aliases = []
        phone = ""
        if isinstance(item, dict):
            phone = str(item.get("phone") or item.get("phone_number") or "")
            aliases = [str(a).lower() for a in item.get("aliases", []) if a]
        else:
            phone = str(item)
        if key == display.lower() or key in aliases:
            return display, _digits(phone)
    return raw, ""


def save_whatsapp_contact(display_name: str, phone_number: str, aliases: str = "") -> str:
    if not display_name or not phone_number:
        return "Kişi adı ve telefon numarası gerekli."
    phone = _digits(phone_number)
    if not phone:
        return "Telefon numarası geçersiz."
    book = _load_phone_book()
    alias_list = [a.strip() for a in re.split(r"[,;]", aliases or "") if a.strip()]
    book[display_name.strip()] = {"phone": phone, "aliases": alias_list}
    _save_phone_book(book)
    return f"{display_name} WhatsApp rehberine kaydedildi."


def send_whatsapp_message(recipient: str, message: str, send_now: bool = False, mode: str = "auto") -> str:
    if not recipient:
        return "Alıcı belirtilmedi."
    if not message:
        return "Mesaj metni belirtilmedi."
    display, phone = _find_contact(recipient)
    encoded = urllib.parse.quote(message)
    if phone:
        url = f"https://wa.me/{phone}?text={encoded}"
    else:
        url = f"https://web.whatsapp.com/send?text={encoded}"
    webbrowser.open(url)
    if phone:
        return f"WhatsApp açıldı: {display}. Windows sürümünde gönderimi onaylamak için Enter'a basman gerekebilir."
    return "WhatsApp Web açıldı; kişi seçip gönderimi onaylaman gerekebilir."
