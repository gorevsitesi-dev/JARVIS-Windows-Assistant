"""Windows uyumlu ekran analizi. PIL ImageGrab ile ekran görüntüsü alır ve Gemini'ye gönderir."""

from __future__ import annotations

import tempfile
from pathlib import Path

from google import genai
from google.genai import types
from PIL import ImageGrab

from app_config import get_app_config_value


def _build_image_part(image_path: Path) -> types.Part:
    data = image_path.read_bytes()
    return types.Part.from_bytes(data=data, mime_type="image/png")


def analyze_screen(query: str, target: str = "active_window") -> str:
    api_key = str(get_app_config_value("gemini_api_key", "") or "").strip()
    if not api_key:
        return "Ekran analizi için önce Gemini API anahtarını girmen gerekiyor."
    try:
        img = ImageGrab.grab(all_screens=True)
    except Exception as exc:
        return f"Ekran görüntüsü alınamadı: {exc}"
    tmp_path = Path(tempfile.gettempdir()) / "jarvis_screen_windows.png"
    try:
        img.save(tmp_path)
        client = genai.Client(api_key=api_key)
        prompt = (
            "Windows üzerinde çalışan JARVIS için ekran görüntüsünü analiz et. "
            "Kullanıcının sorusuna kısa ve doğrudan Türkçe cevap ver.\n"
            f"Soru: {query or 'Ekranda ne var?'}"
        )
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=[prompt, _build_image_part(tmp_path)],
        )
        return (getattr(response, "text", "") or "Ekran analizinden metin yanıt alınamadı.").strip()
    except Exception as exc:
        return f"Ekran analizi başarısız: {exc}"
