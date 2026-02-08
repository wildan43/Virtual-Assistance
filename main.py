import cv2
import os
import numpy as np
import pyttsx3
import tkinter as tk
from tkinter import messagebox, simpledialog
import speech_recognition as sr
import psutil
import pyautogui
import time

# Fungsi TTS (Text-to-Speech) dalam bahasa Indonesia
def bicara(teks):
    mesin = pyttsx3.init()
    mesin.setProperty('rate', 150)
    mesin.setProperty('volume', 1)
    suara = mesin.getProperty('voices')
    mesin.setProperty('voice', suara[0].id)
    mesin.say(teks)
    mesin.runAndWait()

# Fungsi menampilkan pesan dengan Tkinter
def tampilkan_pesan():
    root = tk.Tk()
    root.withdraw()
    messagebox.showinfo("GiggleGate", "Selamat datang! Akses diterima.")
    root.destroy()

# Fungsi meminta input menggunakan Tkinter
def input_gui(prompt):
    root = tk.Tk()
    root.withdraw()  # Menyembunyikan jendela utama
    return simpledialog.askstring("Input", prompt, parent=root)

# Fungsi mendengarkan perintah suara
def dengar_perintah():
    recognizer = sr.Recognizer()
    with sr.Microphone() as sumber:
        print("Silakan bicara...")
        audio = recognizer.listen(sumber)
    try:
        perintah = recognizer.recognize_google(audio, language="id-ID")
        print(f"Perintah: {perintah}")
        return perintah.lower()
    except sr.UnknownValueError:
        print("Tidak mengerti perintah.")
        return None
    except sr.RequestError:
        print("Gagal terhubung ke layanan pengenalan suara.")
        return None

# Fungsi mencari aplikasi
def cari_aplikasi(nama_aplikasi):
    program_files = ["C:\\Program Files", "C:\\Program Files (x86)", "C:\\ProgramData\\Microsoft\\Windows\\Start Menu\\Programs"]
    for directory in program_files:
        for root, dirs, files in os.walk(directory):
            for file in files:
                if file.lower().startswith(nama_aplikasi.lower()) and file.endswith(".exe"):
                    return os.path.join(root, file)
    return None

# Fungsi membuka aplikasi
def buka_aplikasi(nama_aplikasi):
    if nama_aplikasi == "notepad":
        bicara("Aplikasi Notepad berhasil dibuka. Silakan sebutkan teks yang ingin ditulis. Katakan 'stop' untuk berhenti.")
        os.system("notepad.exe")
        time.sleep(2)  # Memberi waktu agar Notepad terbuka
        try:
            while True:
                teks = dengar_perintah()
                if teks == "stop":
                    bicara("Penulisan selesai.")
                    break
                elif teks:
                    pyautogui.typewrite(teks + " ")
                    print(f"Ditambahkan: {teks}")
                else:
                    bicara("Tidak ada teks yang ditangkap, coba lagi.")
        except IOError:
            print("Terjadi kesalahan saat mengetik.")
            bicara("Terjadi kesalahan saat mengetik.")
    elif nama_aplikasi == "youtube":
        bicara("Membuka YouTube di Chrome.")
        os.system("start chrome https://www.youtube.com")
    else:
        path = cari_aplikasi(nama_aplikasi)
        if path:
            try:
                os.startfile(path)
                bicara(f"Aplikasi {nama_aplikasi} berhasil dibuka.")
            except OSError:
                print(f"Gagal membuka {nama_aplikasi}.")
                bicara(f"Gagal membuka {nama_aplikasi}.")
        else:
            bicara(f"Aplikasi {nama_aplikasi} tidak ditemukan.")
        
# Fungsi menutup aplikasi
def buka_aplikasi(nama_aplikasi):
    if nama_aplikasi == "notepad":
        bicara("Aplikasi Notepad berhasil dibuka. Silakan sebutkan teks yang ingin ditulis. Katakan 'stop' untuk berhenti.")
        os.system("notepad.exe")
        time.sleep(2)  # Memberi waktu agar Notepad terbuka
        try:
            while True:
                teks = dengar_perintah()
                if teks == "stop":
                    bicara("Penulisan selesai.")
                    break
                elif teks:
                    pyautogui.typewrite(teks + " ")
                    print(f"Ditambahkan: {teks}")
                else:
                    bicara("Tidak ada teks yang ditangkap, coba lagi.")
        except IOError:
            print("Terjadi kesalahan saat mengetik.")
            bicara("Terjadi kesalahan saat mengetik.")
    elif nama_aplikasi == "youtube":
        bicara("Membuka YouTube di Chrome.")
        os.system("start chrome https://www.youtube.com")
    elif nama_aplikasi == "screenshot":
        ambil_screenshot()
    else:
        path = cari_aplikasi(nama_aplikasi)
        if path:
            try:
                os.startfile(path)
                bicara(f"Aplikasi {nama_aplikasi} berhasil dibuka.")
            except OSError:
                print(f"Gagal membuka {nama_aplikasi}.")
                bicara(f"Gagal membuka {nama_aplikasi}.")
        else:
            bicara(f"Aplikasi {nama_aplikasi} tidak ditemukan.")

# Fungsi mengambil screenshot

def ambil_screenshot():
    bicara("Mengambil screenshot.")
    screenshot = pyautogui.screenshot()
    file_path = "screenshot.png"
    screenshot.save(file_path)
    bicara(f"Screenshot telah diambil dan disimpan sebagai {file_path}.")
    print(f"Screenshot disimpan di {file_path}")

def tutup_aplikasi(nama_aplikasi):
    for proc in psutil.process_iter():
        if nama_aplikasi.lower() in proc.name().lower():
            proc.terminate()
            bicara(f"Aplikasi {nama_aplikasi} berhasil ditutup.")
            return
    bicara(f"Aplikasi {nama_aplikasi} tidak ditemukan.")

# Fungsi pendaftaran wajah
def daftar_wajah(nama, nim):
    video_capture = cv2.VideoCapture(0)
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    wajah_terdaftar = []
    
    print("Mengambil data wajah Anda...")
    bicara("Silakan hadapkan wajah Anda ke kamera. Proses akan memakan waktu beberapa detik.")
    
    frame_count = 0
    while len(wajah_terdaftar) < 30:
        ret, frame = video_capture.read()
        if not ret:
            print("Gagal membaca dari kamera")
            break
            
        abu_abu = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        wajah = face_cascade.detectMultiScale(abu_abu, 1.1, 5)

        for (x, y, w, h) in wajah:
            wajah_terpotong = abu_abu[y:y+h, x:x+w]
            wajah_terdaftar.append(cv2.resize(wajah_terpotong, (100, 100)))
            print(f"Wajah terdeteksi: {len(wajah_terdaftar)}/30")
        
        frame_count += 1
        time.sleep(0.1)  # Delay kecil untuk stabilitas
        
        # Berhenti jika sudah terlalu banyak frame tanpa deteksi
        if frame_count > 300 and len(wajah_terdaftar) < 10:
            print("Wajah tidak terdeteksi dengan baik. Pastikan wajah Anda menghadap kamera.")
            break

    np.save(f"{nama}_{nim}_wajah.npy", wajah_terdaftar)
    video_capture.release()
    print(f"Total {len(wajah_terdaftar)} sampel wajah tersimpan.")
    bicara(f"Wajah telah terdaftar dengan {len(wajah_terdaftar)} sampel.")

    bicara("Silakan sebutkan kata sandi suara untuk verifikasi.")
    suara_kata_sandi = dengar_perintah()
    if suara_kata_sandi:
        with open(f"{nama}_{nim}_suara.txt", "w") as file:
            file.write(suara_kata_sandi)
        bicara("Kata sandi suara telah disimpan.")
    else:
        bicara("Gagal merekam kata sandi suara.")

# Fungsi verifikasi suara
def verifikasi_suara(nama, nim):
    file_suara = f"{nama}_{nim}_suara.txt"
    if not os.path.exists(file_suara):
        bicara("Kata sandi suara tidak ditemukan.")
        return False

    with open(file_suara, "r") as file:
        kata_sandi_terdaftar = file.read().strip()

    bicara("Silakan sebutkan kata sandi suara.")
    suara = dengar_perintah()
    return suara == kata_sandi_terdaftar

# Fungsi verifikasi wajah
def verifikasi_wajah(nama, nim):
    file_wajah = f"{nama}_{nim}_wajah.npy"
    if not os.path.exists(file_wajah):
        bicara("Wajah belum terdaftar.")
        return False

    wajah_terdaftar = np.load(file_wajah, allow_pickle=True)
    
    if len(wajah_terdaftar) == 0:
        print("Data wajah kosong.")
        return False

    # Pembuatan model pengenal wajah
    model = cv2.face.LBPHFaceRecognizer_create()
    labels = np.arange(len(wajah_terdaftar))
    model.train(wajah_terdaftar, labels)

    # Inisialisasi kamera
    video_capture = cv2.VideoCapture(0)
    if not video_capture.isOpened():
        print("Kamera tidak dapat diakses.")
        return False

    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

    start_time = time.time()
    timeout = 15  # waktu dalam detik untuk mencoba deteksi wajah
    
    print("Memverifikasi wajah Anda...")
    bicara("Silakan hadapkan wajah Anda ke kamera untuk verifikasi.")
    frame_count = 0

    while True:
        ret, frame = video_capture.read()
        if not ret:
            print("Gagal membaca frame dari kamera.")
            break

        abu_abu = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        wajah = face_cascade.detectMultiScale(abu_abu, scaleFactor=1.1, minNeighbors=5, minSize=(50, 50))

        for (x, y, w, h) in wajah:
            wajah_terpotong = cv2.resize(abu_abu[y:y+h, x:x+w], (100, 100))
            label, kepercayaan = model.predict(wajah_terpotong)

            if kepercayaan < 100:
                print(f"Wajah dikenali! (confidence: {kepercayaan:.2f})")
                bicara("Wajah terverifikasi.")
                video_capture.release()
                return True
        
        frame_count += 1
        if frame_count % 10 == 0:
            print(f"Mencoba mengenali wajah... ({int(time.time() - start_time)}s)")
        
        time.sleep(0.1)  # Delay kecil untuk stabilitas

        # Jika waktu habis
        if (time.time() - start_time) > timeout:
            print("Waktu habis, wajah tidak dikenali.")
            bicara("Wajah tidak dikenali.")
            break

    video_capture.release()
    return False

# Fungsi utama untuk daftar atau login
def utama():
    pilihan = input_gui("Pilih opsi: 1. Daftar, 2. Login")
    if pilihan == '1':
        nama = input_gui("Masukkan nama:")
        nim = input_gui("Masukkan NIM:")
        daftar_wajah(nama, nim)
    elif pilihan == '2':
        nama = input_gui("Masukkan nama:")
        nim = input_gui("Masukkan NIM:")
        if verifikasi_wajah(nama, nim) and verifikasi_suara(nama, nim):
            tampilkan_pesan()
            
            # Tambahkan logika untuk membuka dan menutup aplikasi dengan suara
            while True:
                bicara("Silakan sebutkan perintah:")
                perintah = dengar_perintah()
                if perintah is None:
                    bicara("Saya tidak mengerti. Silakan coba lagi.")
                    continue

                if 'exit' in perintah:
                    bicara("Keluar dari program.")
                    break
                
                if 'buka' in perintah:
                    nama_aplikasi = perintah.replace('buka', '').strip()
                    buka_aplikasi(nama_aplikasi)
                elif 'tutup' in perintah:
                    nama_aplikasi = perintah.replace('tutup', '').strip()
                    tutup_aplikasi(nama_aplikasi)
                else:
                    bicara("Perintah tidak valid. Silakan coba lagi.")
        else:
            bicara("Akses ditolak.")
    else:
        bicara("Pilihan tidak valid.")

if __name__ == "__main__":
    utama()
