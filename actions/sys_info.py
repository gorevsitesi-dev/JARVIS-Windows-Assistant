"""Windows uyumlu sistem bilgisi."""

import datetime
import socket

try:
    import psutil
    HAS_PSUTIL = True
except ImportError:
    HAS_PSUTIL = False


def sys_info(query: str) -> str:
    query = (query or "all").lower().strip()
    results = []
    if query in ("battery", "pil", "all"):
        results.append(_battery())
    if query in ("cpu", "işlemci", "islemci", "all"):
        results.append(_cpu())
    if query in ("ram", "bellek", "memory", "all"):
        results.append(_ram())
    if query in ("disk", "depolama", "all"):
        results.append(_disk())
    if query in ("time", "saat", "zaman", "all"):
        results.append(f"Saat: {datetime.datetime.now().strftime('%H:%M:%S')}")
    if query in ("date", "tarih", "all"):
        results.append(f"Tarih: {datetime.datetime.now().strftime('%d.%m.%Y, %A')}")
    if query in ("network", "ağ", "ag", "wifi", "all"):
        results.append(_network())
    if not results:
        results.append("Bilinmeyen sorgu. battery/cpu/ram/disk/time/date/network/all kullanın.")
    return "\n".join(r for r in results if r)


def _battery() -> str:
    if HAS_PSUTIL:
        bat = psutil.sensors_battery()
        if bat:
            status = "Şarj oluyor" if bat.power_plugged else "Pilde"
            return f"Pil: %{bat.percent:.0f} — {status}"
    return "Pil bilgisi alınamadı."


def _cpu() -> str:
    if HAS_PSUTIL:
        usage = psutil.cpu_percent(interval=0.5)
        count = psutil.cpu_count(logical=True)
        freq = psutil.cpu_freq()
        freq_str = f", {freq.current:.0f} MHz" if freq else ""
        return f"CPU: %{usage:.1f} kullanım — {count} çekirdek{freq_str}"
    return "CPU bilgisi için psutil gerekli."


def _ram() -> str:
    if HAS_PSUTIL:
        vm = psutil.virtual_memory()
        return f"RAM: {vm.used/(1024**3):.1f}GB / {vm.total/(1024**3):.1f}GB kullanımda (%{vm.percent:.0f})"
    return "RAM bilgisi için psutil gerekli."


def _disk() -> str:
    if HAS_PSUTIL:
        du = psutil.disk_usage("C:/")
        return f"Disk (C:): {du.used/(1024**3):.1f}GB kullanıldı, {du.free/(1024**3):.1f}GB boş (toplam {du.total/(1024**3):.1f}GB)"
    return "Disk bilgisi için psutil gerekli."


def _network() -> str:
    try:
        host = socket.gethostname()
        ip = socket.gethostbyname(host)
        return f"Ağ: {host} / IP {ip}"
    except Exception:
        return "Ağ bağlantısı bulunamadı."
