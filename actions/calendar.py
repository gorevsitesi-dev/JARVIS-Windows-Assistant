"""Windows sürümü için takvim köprüsü.

Apple EventKit/Swift tabanlı macOS takvim entegrasyonu Windows'ta çalışmaz.
Bu dosya uygulamanın çökmeden açılması için aynı fonksiyonları güvenli mesajlarla sağlar.
"""


def get_calendar_events(query: str = "today", limit: int = 6) -> str:
    return (
        "Takvim özelliği bu Windows paketinde devre dışı. "
        "macOS Apple Calendar entegrasyonu Windows'ta çalışmadığı için Outlook/Google Calendar "
        "bağlantısı ayrıca eklenmelidir."
    )


def add_calendar_event(title: str, start_iso: str, end_iso: str = "", notes: str = "", calendar_name: str = "") -> str:
    return "Windows sürümünde takvime etkinlik ekleme henüz desteklenmiyor."


def delete_calendar_event(query: str, start_iso: str = "", end_iso: str = "") -> str:
    return "Windows sürümünde takvim etkinliği silme henüz desteklenmiyor."
