# Kemnaker Absensi Automation 🤖

Otomasi pengisian absensi magang Kemnaker menggunakan Python Selenium dan Google Gemini AI.

## ✨ Fitur

- ✅ Login otomatis ke akun Kemnaker
- ✅ Navigasi otomatis ke dashboard monitoring
- ✅ Pemilihan tanggal otomatis (hari ini)
- ✅ Generate konten laporan dengan AI (Gemini)
- ✅ Pengisian form lengkap otomatis
- ✅ Submit laporan otomatis
- ✅ Logging untuk tracking aktivitas

## 📋 Prerequisites

- Python 3.8 atau lebih baru
- Google Chrome browser
- Akun Magang Kemnaker
- Google Gemini API Key ([Dapatkan di sini](https://makersuite.google.com/app/apikey))

## 🚀 Setup

### 1. Clone atau Download Project

```bash
cd "d:\Magang Kemanker\absen-maganghub"
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Konfigurasi Environment

Copy file `.env.example` menjadi `.env`:

```bash
copy .env.example .env
```

Edit file `.env` dan isi dengan kredensial Anda:

```env
# Kemnaker Credentials
KEMNAKER_NIK=nik_anda
KEMNAKER_PASSWORD=password_anda

# Google Gemini API
GEMINI_API_KEY=your_gemini_api_key_here

# Browser Settings
HEADLESS_MODE=false
BROWSER_TIMEOUT=30

# Absensi Settings
DEFAULT_KEHADIRAN=Hadir

# Context untuk AI Generation
CONTEXT_URAIAN=Mengerjakan tugas pengembangan sistem informasi
CONTEXT_PEMBELAJARAN=Belajar tentang pengembangan aplikasi web modern
CONTEXT_KENDALA=Tidak ada kendala berarti
```

## 📖 Cara Penggunaan

### Basic Usage

```bash
python main.py
```

### Custom Context (Edit langsung di main.py)

```python
custom_context = {
    'uraian': 'Melakukan analisis dan desain database',
    'pembelajaran': 'Mempelajari best practices database design',
    'kendala': 'Tidak ada kendala'
}

run_absensi(custom_context)
```

## 📁 Struktur Project

```
absen-maganghub/
├── config/
│   └── settings.py          # Konfigurasi aplikasi
├── src/
│   ├── auth/
│   │   └── login.py         # Handler login
│   ├── automation/
│   │   ├── navigator.py     # Navigasi halaman
│   │   ├── date_selector.py # Pemilihan tanggal
│   │   └── form_filler.py   # Pengisian form
│   ├── ai/
│   │   └── gemini_generator.py  # Generate konten dengan AI
│   └── utils/
│       ├── browser.py       # Setup browser
│       ├── logger.py        # Logging system
│       └── helpers.py       # Helper functions
├── logs/                    # Log files (auto-generated)
├── screenshots/             # Screenshots (auto-generated)
├── .env                     # Environment variables (JANGAN DI-COMMIT!)
├── .env.example             # Template environment variables
├── .gitignore
├── requirements.txt
├── main.py                  # Entry point
└── README.md
```

## 🔧 Troubleshooting

### Error: "KEMNAKER_NIK tidak ditemukan di .env"

Pastikan file `.env` sudah dibuat dan diisi dengan benar.

### Error: ChromeDriver issues

Script akan otomatis download ChromeDriver yang sesuai. Pastikan koneksi internet stabil.

### Error: "Could not find 'Lapor Aktivitas' button"

Website mungkin berubah struktur. Coba jalankan dalam mode non-headless (`HEADLESS_MODE=false`) untuk debug.

### Error: Gemini API rate limit

Tunggu beberapa saat atau upgrade ke paid tier Gemini API.

## ⚙️ Konfigurasi Lanjutan

### Headless Mode

Untuk menjalankan tanpa membuka browser:

```env
HEADLESS_MODE=true
```

### Custom Timeout

Jika koneksi lambat, tingkatkan timeout:

```env
BROWSER_TIMEOUT=60
```

### Kehadiran

Ubah status kehadiran default:

```env
DEFAULT_KEHADIRAN=Hadir
# atau: Tidak Hadir dengan keterangan
# atau: Tidak hadir tanpa keterangan
```

## 🤖 Scheduling Otomatis

### Windows Task Scheduler

1. Buka Task Scheduler
2. Create Basic Task
3. Trigger: Daily, pilih waktu (misal 08:00)
4. Action: Start a program
   - Program: `python.exe`
   - Arguments: `main.py`
   - Start in: `d:\Magang Kemanker\absen-maganghub`

### Python Schedule (Alternatif)

Buat file `scheduler.py`:

```python
import schedule
import time
from main import run_absensi

def job():
    print("Running scheduled absensi...")
    run_absensi()

# Run setiap hari jam 08:00
schedule.every().day.at("08:00").do(job)

print("Scheduler started. Waiting for scheduled time...")
while True:
    schedule.run_pending()
    time.sleep(60)
```

Jalankan:

```bash
python scheduler.py
```

## 📝 Logs

Log disimpan di folder `logs/` dengan format:

```
logs/absensi_YYYYMMDD.log
```

## ⚠️ Important Notes

- **Jangan commit file `.env`** ke version control
- Gunakan script ini dengan bijak dan sesuai aturan
- Pastikan konten yang di-generate sesuai dengan aktivitas sebenarnya
- Script ini untuk membantu, bukan untuk berbohong dalam laporan

## 🛡️ Security

- Credentials disimpan di `.env` (tidak di-commit)
- API keys tidak di-hardcode
- Password tidak di-log

## 📄 License

Personal use only.

## 🤝 Support

Jika ada masalah, cek:

1. File log di folder `logs/`
2. Screenshot di folder `screenshots/` (jika ada error)
3. Pastikan semua dependencies ter-install
4. Pastikan kredensial benar

---

**Disclaimer**: Script ini dibuat untuk memudahkan proses absensi. Pastikan isi laporan tetap sesuai dengan aktivitas yang sebenarnya dilakukan.
