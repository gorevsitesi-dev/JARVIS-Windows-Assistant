"""Windows uyumlu TTS. Önce pyttsx3, olmazsa PowerShell System.Speech kullanır."""

import subprocess
import threading


def _speak_with_pyttsx3(text: str) -> bool:
    try:
        import pyttsx3
        engine = pyttsx3.init()
        engine.setProperty("rate", 175)
        engine.say(text)
        engine.runAndWait()
        return True
    except Exception:
        return False


def _speak_with_powershell(text: str) -> None:
    safe = text.replace("'", "''")
    script = (
        "Add-Type -AssemblyName System.Speech; "
        "$s = New-Object System.Speech.Synthesis.SpeechSynthesizer; "
        f"$s.Speak('{safe}')"
    )
    subprocess.run(["powershell", "-NoProfile", "-Command", script], check=False)


def speak_text(text: str, on_done=None, blocking: bool = False):
    if not text or not text.strip():
        if on_done:
            on_done()
        return
    text = text[:500] + ("..." if len(text) > 500 else "")

    def _run():
        if not _speak_with_pyttsx3(text):
            try:
                _speak_with_powershell(text)
            except Exception:
                pass
        if on_done:
            on_done()

    if blocking:
        _run()
    else:
        threading.Thread(target=_run, daemon=True).start()


def get_available_voices() -> list[str]:
    try:
        import pyttsx3
        engine = pyttsx3.init()
        return [v.name for v in engine.getProperty("voices")]
    except Exception:
        return []
