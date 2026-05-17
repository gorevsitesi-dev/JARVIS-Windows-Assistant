"""Windows sürümü için hatırlatıcı köprüsü."""


def get_reminders(query: str = "upcoming", limit: int = 8, list_name: str = "") -> str:
    return (
        "Hatırlatıcılar özelliği bu Windows paketinde devre dışı. "
        "macOS Apple Reminders entegrasyonu Windows'ta çalışmadığı için Microsoft To Do/Outlook "
        "bağlantısı ayrıca eklenmelidir."
    )


def add_reminder(title: str, due_iso: str = "", notes: str = "", list_name: str = "") -> str:
    return "Windows sürümünde hatırlatıcı ekleme henüz desteklenmiyor."
