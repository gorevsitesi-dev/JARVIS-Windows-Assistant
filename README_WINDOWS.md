# JARVIS — Windows Sürümü

Bu paket, orijinal macOS odaklı JARVIS projesinin Windows üzerinde açılıp kullanılabilmesi için uyarlanmış sürümüdür.

## Kurulum

1. Windows için Python 3.10 veya daha yeni sürümü kurun.
2. Bu klasörde `setup.bat` dosyasına çift tıklayın.
3. Kurulum bitince isterseniz hemen başlatın veya daha sonra `run.bat` çalıştırın.
4. İlk açılışta Gemini API anahtarınızı girin.

## Windows'a uyarlananlar

- `open` komutları Windows `start` / `webbrowser` davranışına çevrildi.
- `say` TTS yerine `pyttsx3` ve PowerShell `System.Speech` eklendi.
- `afplay` ses oynatma yerine PowerShell `MediaPlayer` kullanıldı.
- Tarayıcı, YouTube, Spotify link açma işlemleri Windows uyumlu hale getirildi.
- Sistem bilgisi `psutil` ile Windows uyumlu hale getirildi.
- Ekran analizi Swift/macOS helper yerine PIL `ImageGrab` ile çalışacak şekilde düzenlendi.
- WhatsApp mesajı Windows'ta WhatsApp Web/URL olarak açılır; gönderimi kullanıcı onaylar.

## Sınırlamalar

Apple Calendar ve Apple Reminders entegrasyonları Windows'ta çalışmadığı için devre dışıdır. İleride Outlook, Microsoft To Do veya Google Calendar entegrasyonu eklenebilir.

## Not

Mikrofon için PyAudio kurulumu bazı sistemlerde ek Windows derleme araçları isteyebilir. Hata alırsanız Python sürümünüzün güncel olduğundan emin olun ve `pip install pipwin && pipwin install pyaudio` komutunu deneyin.
