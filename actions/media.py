"""Windows uyumlu medya oynatma."""

import urllib.parse
import webbrowser
from actions.browser import browser_control


def _play_youtube(query: str) -> str:
    return browser_control("play_youtube", query=query)


def _play_spotify(query: str, autoplay: bool = True) -> str:
    encoded = urllib.parse.quote(query.strip())
    webbrowser.open(f"spotify:search:{encoded}")
    return f"Spotify araması açıldı: {query}"


def play_media(query: str, provider: str = "auto", autoplay: bool = True) -> str:
    if not query or not query.strip():
        return "Çalınacak içerik belirtilmedi."
    normalized = (provider or "auto").strip().lower()
    if normalized in {"spotify"}:
        return _play_spotify(query, autoplay=autoplay)
    if normalized in {"youtube", "yt", "youtube music", "auto", "apple_music", "apple music", "music"}:
        if normalized in {"apple_music", "apple music", "music"}:
            return "Apple Music otomasyonu Windows sürümünde desteklenmiyor. YouTube açılıyor.\n" + _play_youtube(query)
        return _play_youtube(query)
    return _play_youtube(query)
