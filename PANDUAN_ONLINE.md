# Panduan Membuat Aplikasi Versi Online

Panduan ini menjelaskan cara membuat Aplikasi Analisis Google Trends bisa dibuka lewat internet, dengan alamat seperti `https://trends-nama-anda.streamlit.app`. Semua langkah gratis dan dikerjakan lewat browser, tanpa perintah `git`.

**Alur singkat:**

```
1. Coba di laptop      2. Akun GitHub       3. Unggah proyek      4. Deploy di Streamlit
   streamlit run   ->     github.com    ->     ke repositori   ->    share.streamlit.io
   app_web.py             (gratis)             (drag & drop)         -> dapat link online
```

Perkiraan waktu: 30–45 menit untuk pertama kali.

---

## Daftar Isi
- [Bagian 1. Mencoba Versi Web di Laptop](#bagian-1-mencoba-versi-web-di-laptop)
- [Bagian 2. Membuat Akun GitHub](#bagian-2-membuat-akun-github)
- [Bagian 3. Membuat Repositori dan Mengunggah Proyek](#bagian-3-membuat-repositori-dan-mengunggah-proyek)
- [Bagian 4. Deploy ke Streamlit Community Cloud](#bagian-4-deploy-ke-streamlit-community-cloud)
- [Bagian 5. Mengubah Aplikasi yang Sudah Online](#bagian-5-mengubah-aplikasi-yang-sudah-online)
- [Bagian 6. Masalah yang Sering Terjadi](#bagian-6-masalah-yang-sering-terjadi)
- [Bagian 7. Perbedaan Versi Desktop dan Versi Web](#bagian-7-perbedaan-versi-desktop-dan-versi-web)

---

## Bagian 1. Mencoba Versi Web di Laptop

Sebelum dibuat online, pastikan versi web berjalan di laptop sendiri.

1. Buka Command Prompt di folder proyek (folder yang berisi `app_web.py`).
2. Instal library (cukup sekali, termasuk Streamlit):
   ```
   pip install -r requirements.txt
   ```
3. Jalankan aplikasi web:
   ```
   streamlit run app_web.py
   ```
4. Browser akan terbuka otomatis di alamat `http://localhost:8501`. Jika tidak terbuka, salin alamat itu ke browser.
5. Di panel kiri, pilih **Pakai contoh data**. Ringkasan, grafik, dan tombol unduh laporan harus tampil.
6. Untuk menghentikan, kembali ke Command Prompt dan tekan `Ctrl + C`.

> Alamat `localhost` hanya bisa dibuka di laptop Anda sendiri. Agar bisa dibuka orang lain, lanjutkan ke Bagian 2–4.

Jika muncul pertanyaan email di Command Prompt saat pertama menjalankan Streamlit, cukup tekan **Enter** untuk melewatinya.

---

## Bagian 2. Membuat Akun GitHub

GitHub adalah tempat menyimpan kode secara online. Streamlit mengambil kode aplikasi dari sini.

1. Buka **https://github.com** dan klik **Sign up**.
2. Isi data berikut:
   - **Email:** sebaiknya email kampus atau email yang aktif.
   - **Password:** minimal 15 karakter, atau minimal 8 karakter yang berisi angka dan huruf kecil.
   - **Username:** nama ini akan muncul di alamat repositori, misalnya `ayulestari-bisdig`. Pakai huruf kecil, angka, dan tanda `-` saja.
   - **Negara:** Indonesia.
3. Selesaikan verifikasi (teka-teki gambar), lalu klik **Create account**.
4. Buka email Anda, salin **kode verifikasi** dari GitHub, lalu masukkan ke halaman GitHub.
5. Akun siap. Masuk (**Sign in**) dengan username dan password tadi.

> Simpan username dan password GitHub dengan baik. Akun yang sama akan dipakai untuk masuk ke Streamlit.

---

## Bagian 3. Membuat Repositori dan Mengunggah Proyek

Repositori (*repository* atau *repo*) adalah folder proyek di GitHub.

### 3a. Membuat repositori

1. Setelah masuk GitHub, klik tombol **+** di kanan atas, lalu pilih **New repository**.
2. Isi:
   - **Repository name:** misalnya `analisis-trends`. Tanpa spasi.
   - **Description** (opsional): `Aplikasi analisis Google Trends - UAS Pemrograman Python`.
   - Pilih **Public**. Versi gratis Streamlit hanya bisa mengambil repositori publik.
   - Centang **Add a README file**. Ini membuat repositori tidak kosong, sehingga tombol unggah langsung muncul.
3. Klik **Create repository**.

### 3b. Mengunggah file proyek

1. Di halaman repositori, klik **Add file**, lalu pilih **Upload files**.
2. Buka folder proyek di File Explorer. Pilih semua file dan folder berikut, lalu **seret (drag & drop)** ke halaman GitHub:

   | Wajib diunggah | Jangan diunggah |
   |---|---|
   | `app_web.py` | folder `build`, `dist`, `venv`, `__pycache__`, `hasil` |
   | `utilitas.py`, `analisis.py`, `grafik.py`, `laporan.py` | file `.spec` dan `.exe` |
   | `main.py` | |
   | `requirements.txt` | |
   | `README.md`, `PANDUAN_MODIFIKASI.md`, `PANDUAN_ONLINE.md` | |
   | folder `data` (berisi file CSV) | |

   Seret folder `data` sebagai folder, bukan isinya saja, agar strukturnya tetap `data/nama_file.csv`. Chrome dan Edge bisa menyeret folder. Jika folder tidak ikut terunggah:
   1. Klik **Add file → Create new file**, ketik `data/catatan.txt` di kolom nama file (tanda `/` membuat folder `data`), isi satu kata apa saja, lalu **Commit changes**.
   2. Buka folder `data` di GitHub, klik **Add file → Upload files**, lalu seret file CSV ke sana.

3. Jika GitHub bertanya apakah `README.md` akan ditimpa, pilih ya. README dari proyek lebih lengkap.
4. Di bawah, pada kotak **Commit changes**, tulis pesan singkat, misalnya `Unggah proyek analisis trends`.
5. Klik **Commit changes**. Tunggu sampai daftar file muncul di halaman repositori.
6. Periksa: `app_web.py` dan `requirements.txt` harus berada **langsung di halaman utama repositori**, bukan di dalam folder lain (misalnya bukan `trends_app/app_web.py`).

---

## Bagian 4. Deploy ke Streamlit Community Cloud

1. Buka **https://share.streamlit.io**.
2. Klik **Continue with GitHub**, masuk dengan akun GitHub, lalu klik **Authorize** untuk memberi izin Streamlit membaca repositori Anda.
3. Jika diminta, lengkapi data akun Streamlit (nama, dan sebagainya).
4. Di halaman workspace, klik **Create app** (atau **New app**) di kanan atas.
5. Jika ditanya, pilih **Deploy a public app from GitHub**.
6. Isi formulir:

   | Kolom | Isi |
   |---|---|
   | **Repository** | `username-anda/analisis-trends` |
   | **Branch** | `main` |
   | **Main file path** | `app_web.py` |
   | **App URL** (opsional) | nama alamat, misalnya `trends-ayulestari` |

7. Klik **Deploy**.
8. Tunggu proses pemasangan library, sekitar 2–5 menit. Log proses terlihat di panel kanan. Setelah selesai, aplikasi terbuka otomatis.
9. Salin alamat aplikasi dari address bar, misalnya `https://trends-ayulestari.streamlit.app`, lalu tulis di `README.md` dan kumpulkan bersama tugas.

**Tentang aplikasi yang "tidur":** di versi gratis, aplikasi yang tidak dikunjungi selama 12 jam akan tidur. Saat dibuka lagi, muncul tombol **Yes, get this app back up!**. Klik tombol itu dan tunggu sekitar 30 detik sampai aplikasi aktif kembali. Sebelum demo, buka aplikasi beberapa menit lebih awal.

---

## Bagian 5. Mengubah Aplikasi yang Sudah Online

Aplikasi online otomatis diperbarui setiap kali file di GitHub berubah.

**Mengubah satu file langsung di GitHub:**
1. Buka repositori, klik nama file, misalnya `grafik.py`.
2. Klik ikon **pensil** (Edit this file).
3. Ubah kodenya, misalnya warna di `WARNA = [...]`.
4. Klik **Commit changes**, tulis pesan, lalu **Commit changes** lagi.
5. Tunggu sekitar 1 menit, lalu muat ulang halaman aplikasi.

**Mengganti file dengan versi dari laptop:** klik **Add file → Upload files**, seret file yang sudah diubah, lalu **Commit changes**. File lama dengan nama sama akan diganti.

**Saran:** ubah dan coba dulu di laptop (`streamlit run app_web.py`), baru unggah ke GitHub. Kesalahan lebih cepat ditemukan di laptop.

> Panduan `PANDUAN_MODIFIKASI.md` berlaku juga untuk versi web, karena `grafik.py`, `analisis.py`, `laporan.py`, dan `utilitas.py` dipakai oleh kedua versi. Perubahan di `main.py` (tombol, tab tkinter) hanya berlaku di versi desktop.

---

## Bagian 6. Masalah yang Sering Terjadi

| Gejala / pesan | Penyebab | Solusi |
|---|---|---|
| `'streamlit' is not recognized...` | Streamlit belum terinstal atau tidak ada di PATH | `pip install streamlit`, atau jalankan `python -m streamlit run app_web.py` |
| Repositori tidak muncul di pilihan Streamlit | Repositori private, atau izin GitHub belum diberikan | Jadikan repositori Public (**Settings → General → Danger Zone → Change visibility**) dan ulangi Authorize |
| `This file does not exist` saat deploy | Main file path salah, atau file ada di dalam folder lain | Pastikan `app_web.py` ada di halaman utama repositori dan ejaannya sama persis |
| `ModuleNotFoundError: No module named ...` di log | `requirements.txt` tidak ikut diunggah, atau ada di folder lain | Unggah `requirements.txt` ke halaman utama repositori, lalu klik **Reboot app** di menu aplikasi |
| `ModuleNotFoundError: No module named 'utilitas'` | File modul tidak ikut diunggah | Unggah semua file `.py` |
| Pilihan "Pakai contoh data" kosong | Folder `data` tidak ikut diunggah | Unggah folder `data` beserta file CSV-nya |
| Aplikasi menampilkan error merah setelah kode diubah | Ada kesalahan di kode yang baru diubah | Buka **Manage app** (kanan bawah aplikasi) untuk melihat log, perbaiki file di GitHub |
| Perubahan tidak muncul | Belum di-commit, atau halaman belum dimuat ulang | Pastikan sudah **Commit changes**, tunggu 1 menit, lalu muat ulang |
| "This app has gone to sleep" | Tidak dikunjungi 12 jam | Klik **Yes, get this app back up!** dan tunggu |

---

## Bagian 7. Perbedaan Versi Desktop dan Versi Web

| | Desktop (`main.py`) | Web (`app_web.py`) |
|---|---|---|
| Tampilan | tkinter (jendela aplikasi) | Streamlit (halaman web) |
| Cara menjalankan | `python main.py` atau file `.exe` | `streamlit run app_web.py` atau link online |
| Membuka data | Tombol **Buka File CSV...** | Kotak **unggah file** di panel kiri |
| Menyimpan laporan | Pilih folder, 3 file tersimpan | Tombol **Unduh TXT / XLSX / PNG** |
| Bisa dibuka orang lain | Harus mengirim file | Cukup membagikan link |
| Modul analisis dan grafik | Sama | Sama |

Keduanya bisa ada dalam satu folder proyek. File yang dijalankan saja yang berbeda.
