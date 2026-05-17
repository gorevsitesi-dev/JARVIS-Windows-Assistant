"""Windows uygulama açma yardımcıları."""

import os
import shutil
import subprocess
import webbrowser

APP_ALIASES = {
    "chrome": "chrome",
    "google chrome": "chrome",
    "edge": "msedge",
    "firefox": "firefox",
    "spotify": "spotify",
    "vscode": "code",
    "vs code": "code",
    "code": "code",
    "notepad": "notepad",
    "not defteri": "notepad",
    "calculator": "calc",
    "hesap makinesi": "calc",
    "paint": "mspaint",
    "explorer": "explorer",
    "dosya gezgini": "explorer",
    "terminal": "wt",
    "cmd": "cmd",
    "powershell": "powershell",
    "whatsapp": "whatsapp:",
    "telegram": "telegram",
    "zoom": "zoom",
    "discord": "discord",
    "slack": "slack",
}


def open_app(app_name: str) -> str:
    if not app_name:
        return "Uygulama adı belirtilmedi."
    normalized = app_name.lower().strip()
    resolved = APP_ALIASES.get(normalized, app_name.strip())
    try:
        if resolved.endswith(":"):
            webbrowser.open(resolved)
            return f"{app_name} açıldı."
        exe = shutil.which(resolved)
        if exe:
            subprocess.Popen([exe], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            return f"{app_name} açıldı."
        if os.path.exists(resolved):
            os.startfile(resolved)  # type: ignore[attr-defined]
            return f"{app_name} açıldı."
        subprocess.Popen(["cmd", "/c", "start", "", resolved], shell=False)
        return f"{app_name} açılmaya çalışıldı."
    except Exception as e:
        return f"'{app_name}' açılamadı: {e}"
