# GiggleGate - Virtual Assistant dengan Face & Voice Recognition

Sistem asisten virtual berbasis Python dengan autentikasi multi-faktor menggunakan pengenalan wajah dan suara.

## Fitur

**Autentikasi Aman**

- Pengenalan wajah menggunakan OpenCV LBPH Face Recognizer
- Verifikasi kata sandi suara
- Pendaftaran pengguna baru

**Kontrol Aplikasi dengan Suara**

- Buka/tutup aplikasi Windows
- Dikte teks ke Notepad
- Buka YouTube di browser
- Ambil screenshot

**Text-to-Speech Bahasa Indonesia**

- Feedback audio untuk setiap aksi

## 📋 Persyaratan

- Python 3.7+
- Webcam
- Mikrofon
- Windows OS

## Instalasi

### 1. Aktifkan Virtual Environment (Jika Ada)

```bash
# Di direktori project
myenv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

**Catatan**: Jika instalasi PyAudio gagal di Windows:

```bash
pip install pipwin
pipwin install pyaudio
```

## Cara Menjalankan

### Menjalankan Program Utama

```bash
python main.py
```

### Alternatif (versi lain)

```bash
python index.py
```

## Cara Penggunaan

### 1. Pendaftaran (Pertama Kali)

- Pilih opsi **1. Daftar**
- Masukkan nama dan NIM
- Arahkan wajah ke kamera (akan mengambil 30 sampel)
- Tekan `q` untuk selesai
- Sebutkan kata sandi suara saat diminta

### 2. Login

- Pilih opsi **2. Login**
- Masukkan nama dan NIM yang sama
- Verifikasi wajah di depan kamera
- Sebutkan kata sandi suara

### 3. Perintah Suara

Setelah login berhasil, Anda dapat menggunakan perintah:

| Perintah                        | Aksi                              |
| ------------------------------- | --------------------------------- |
| `"buka notepad"`                | Membuka Notepad dengan mode dikte |
| `"buka youtube"`                | Membuka YouTube di Chrome         |
| `"buka [nama aplikasi]"`        | Membuka aplikasi lain             |
| `"tutup [nama aplikasi]"`       | Menutup aplikasi                  |
| `"buka screenshot"`             | Mengambil screenshot              |
| `"exit"` atau `"tutup program"` | Keluar dari program               |

## File Data

Data autentikasi disimpan dengan format:

- `{Nama}_{NIM}_wajah.npy` - Data encoding wajah
- `{Nama}_{NIM}_suara.txt` - Kata sandi suara

## Troubleshooting

### Masalah Mikrofon

```python
# Pastikan mikrofon terhubung dan diizinkan
# Check di Windows Settings > Privacy > Microphone
```

### Masalah Kamera

```python
# Pastikan kamera tidak digunakan aplikasi lain
# Check di Task Manager
```

### Error "No module named 'cv2.face'"

```bash
pip uninstall opencv-python
pip install opencv-contrib-python
```

### Error PyAudio

```bash
# Download wheel dari: https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio
pip install [path_to_downloaded_whl_file]
```

## Teknologi yang Digunakan

- **OpenCV**: Face detection dan recognition
- **NumPy**: Manipulasi array data wajah
- **SpeechRecognition**: Pengenalan suara
- **pyttsx3**: Text-to-speech
- **psutil**: Manajemen proses
- **PyAutoGUI**: Automasi keyboard/mouse
- **Tkinter**: GUI dialogs

## Keamanan

- Data wajah tersimpan lokal (.npy files)
- Password suara tersimpan plain text (untuk demo)
- Tidak ada transmisi data ke server

---

**Note**: Pastikan Python dan semua dependencies terinstall dengan benar sebelum menjalankan program.
