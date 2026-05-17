# JARVIS Windows — Emir Alp

## 🇹🇷 Türkçe

JARVIS Windows, Windows 10/11 için hazırlanmış kişisel AI masaüstü asistanıdır. Gemini API ile yazılı/sesli sohbet, tarayıcı işlemleri, YouTube ve Spotify yönlendirmeleri, sistem bilgisi, ekran analizi ve WhatsApp Web bağlantısı gibi özellikler içerir.

### Kurulum

```bat
setup.bat
```

veya manuel olarak:

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy config\api_keys.example.json config\api_keys.json
python main.py
```

İlk açılışta Gemini API anahtarınızı girmeniz gerekir. YouTube Data API anahtarı opsiyoneldir.

### Özellikler

- Gemini destekli yazılı ve sesli sohbet
- Windows uyumlu uygulama ve web açma işlemleri
- YouTube video ve kanal istatistik akışları
- Spotify araması açma
- Sistem bilgisi ve sağlık/fitness yardımcı modülleri
- Ekran görüntüsü analizi
- WhatsApp Web bağlantısı açma

### Notlar

Apple Calendar, Apple Reminders ve Apple Music gibi macOS odaklı entegrasyonlar Windows sürümünde devre dışıdır. Mikrofon modülü için PyAudio kurulumunda sorun yaşarsanız Python sürümünüzü kontrol edin veya Windows uyumlu PyAudio kurulum yöntemlerini deneyin.

---

## 🇬🇧 English

JARVIS Windows is a personal AI desktop assistant prepared for Windows 10/11. It includes Gemini-powered text/voice chat, browser actions, YouTube and Spotify workflows, system information, screen analysis, and WhatsApp Web linking.

### Installation

```bat
setup.bat
```

or manually:

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy config\api_keys.example.json config\api_keys.json
python main.py
```

You need to enter your Gemini API key on first launch. The YouTube Data API key is optional.

### Features

- Gemini-powered text and voice chat
- Windows-compatible app and web opening actions
- YouTube video/channel statistic flows
- Spotify search opening
- System information and health/fitness helper modules
- Screen capture analysis
- WhatsApp Web linking

### Notes

macOS-focused integrations such as Apple Calendar, Apple Reminders, and Apple Music are disabled in the Windows version. If PyAudio installation fails, check your Python version or use a Windows-compatible PyAudio installation method.
