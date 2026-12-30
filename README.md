# Aplikasi Desktop Analisis Google Trends

Aplikasi desktop sederhana untuk menganalisis data **Google Trends**. Aplikasi ini membandingkan minat pencarian beberapa kata kunci, misalnya Shopee, TikTok Shop, dan Tokopedia, atau beberapa kuliner yang sedang viral. Hasilnya ditampilkan dalam bentuk tabel ringkasan, temuan otomatis, dan grafik. Laporannya bisa disimpan ke file TXT, Excel, dan PNG.

Proyek ini dibuat sebagai contoh proyek akhir mata kuliah **Pemrograman Python (Basic Programming)**, Program Studi Bisnis Digital.

---

## Daftar Isi
1. [Fitur](#1-fitur)
2. [Struktur Folder](#2-struktur-folder)
3. [Kebutuhan](#3-kebutuhan)
4. [Instalasi](#4-instalasi)
5. [Menjalankan Aplikasi](#5-menjalankan-aplikasi)
6. [Mengambil Data dari Google Trends](#6-mengambil-data-dari-google-trends)
7. [Cara Memakai Aplikasi](#7-cara-memakai-aplikasi)
8. [Penjelasan Kode per Modul](#8-penjelasan-kode-per-modul)
9. [Materi Kuliah yang Dipakai](#9-materi-kuliah-yang-dipakai)
10. [Ide Pengembangan](#10-ide-pengembangan)
11. [Membuat File .exe (Opsional)](#11-membuat-file-exe-opsional)
12. [Masalah yang Sering Terjadi](#12-masalah-yang-sering-terjadi)
13. [Catatan Data](#13-catatan-data)

---

## 1. Fitur

| Fitur | Keterangan |
|---|---|
| Membuka file CSV Google Trends | Bahasa Inggris maupun Indonesia, periode harian/mingguan/bulanan, nilai `<1` otomatis dibaca |
| Tab **Ringkasan** | Rata-rata, nilai tertinggi, tanggal puncak, nilai terendah, perubahan (%), dan arah tren (Naik/Turun/Stabil) setiap kata kunci |
| Temuan otomatis | Kalimat kesimpulan: kata kunci paling populer, tren paling cepat naik/turun, periode teramai |
| Tab **Grafik Tren** | Grafik garis minat dari waktu ke waktu, bisa dihaluskan dengan rata-rata bergerak |
| Tab **Perbandingan** | Grafik batang rata-rata minat dan porsi minat (%) |
| Tab **Per Bulan** | Peta warna (heatmap) rata-rata minat setiap bulan |
| Tab **Data** | Tabel data yang sudah dirapikan |
| Simpan laporan | `..._laporan.txt`, `..._hasil_analisis.xlsx` (4 sheet), `..._dashboard.png` |
| Mode teks | Bisa dijalankan tanpa jendela, laporan dicetak di terminal |

---

## 2. Struktur Folder

```
trends_app/
├── main.py                  # program utama versi desktop: tampilan jendela (tkinter) + mode teks
├── app_web.py               # program utama versi web/online (Streamlit)
├── utilitas.py              # membaca dan merapikan file CSV Google Trends
├── analisis.py              # menghitung ringkasan, tren, porsi, rata-rata bulanan
├── grafik.py                # membuat grafik dengan Matplotlib
├── laporan.py               # menyusun dan menyimpan laporan TXT, Excel, PNG
├── requirements.txt         # daftar library yang perlu diinstal
├── jalankan_windows.bat     # klik dua kali untuk menjalankan di Windows
├── jalankan_mac_linux.sh    # skrip untuk menjalankan di macOS/Linux
├── README.md                # dokumen ini
├── PANDUAN_MODIFIKASI.md    # cara mengubah tulisan, warna, dashboard, dan menambah fitur
├── PANDUAN_ONLINE.md        # cara membuat akun GitHub, mengunggah proyek, dan deploy online
├── .gitignore               # daftar file yang tidak diunggah ke GitHub
└── data/
    ├── contoh_ecommerce_2026.csv   # contoh data (format Google Trends bahasa Inggris)
    └── contoh_kuliner_2026.csv     # contoh data (format Google Trends bahasa Indonesia)
```

Folder `hasil/` akan dibuat otomatis ketika memakai mode teks.

---

## 3. Kebutuhan

- **Python 3.9 atau lebih baru.** Unduh dari https://www.python.org/downloads/
  - Saat instalasi di Windows, **centang "Add Python to PATH"**.
- **tkinter** untuk tampilan jendela.
  - Windows dan macOS (installer dari python.org): sudah termasuk.
  - Linux (Ubuntu/Debian): `sudo apt install python3-tk`
- Library: `pandas`, `numpy`, `matplotlib`, `openpyxl`, dan `streamlit` untuk versi web (lihat `requirements.txt`).

---

## 4. Instalasi

1. Ekstrak file zip proyek ini ke folder mana saja, misalnya `Documents/trends_app`.
2. Buka folder yang berisi `main.py` dan `requirements.txt`.
   Jika setelah ekstrak ada folder `trends_app` di dalam `trends_app`, masuk ke folder yang **di dalam**.
3. Buka Command Prompt **langsung di folder itu**:
   - Windows: klik *address bar* File Explorer, ketik `cmd`, tekan **Enter**.
   - macOS: klik kanan folder, pilih **New Terminal at Folder**.
   - Atau pindah folder secara manual, misalnya `cd Documents/trends_app`, lalu ketik `dir` (Windows) atau `ls` (macOS/Linux) untuk memastikan `requirements.txt` terlihat.
4. Instal library yang dibutuhkan (cukup sekali):
   ```bash
   pip install -r requirements.txt
   ```
   - Jika `pip` tidak dikenal: pakai `py -m pip install -r requirements.txt` (Windows) atau `pip3` (macOS/Linux).
   - Cara lain tanpa file requirements: `pip install pandas numpy matplotlib openpyxl streamlit`

---

## 5. Menjalankan Aplikasi

**Cara 1: klik dua kali**
- Windows: klik dua kali `jalankan_windows.bat`.
- macOS/Linux: jalankan `./jalankan_mac_linux.sh` dari Terminal.

**Cara 2: dari Command Prompt / Terminal**
```bash
python main.py
```

**Langsung membuka file tertentu**
```bash
python main.py data/contoh_kuliner_2026.csv
```

**Versi web (di browser)**
```bash
streamlit run app_web.py
```
Browser terbuka di `http://localhost:8501`. Untuk membuatnya online agar bisa dibuka siapa saja, ikuti **`PANDUAN_ONLINE.md`**.

**Mode teks (tanpa jendela)**
```bash
python main.py --teks data/contoh_ecommerce_2026.csv
```
Laporan dicetak di layar, dan file hasilnya tersimpan di folder `hasil/`.

---

## 6. Mengambil Data dari Google Trends

1. Buka https://trends.google.com dan pilih **Explore / Jelajahi**.
2. Ketik kata kunci pertama, lalu klik **+ Bandingkan** untuk menambah kata kunci lain (maksimal 5).
3. Atur filter:
   - **Wilayah**: Indonesia (atau provinsi tertentu)
   - **Periode**: misalnya "12 bulan terakhir"
   - **Kategori** dan **jenis pencarian** (Penelusuran Web, YouTube, Google Shopping) bila perlu
4. Pada kotak **Minat seiring waktu**, klik ikon **unduh** (panah ke bawah). File `multiTimeline.csv` akan terunduh.
5. Ganti nama file agar mudah dikenali, misalnya `ecommerce_2026.csv`, lalu simpan di folder `data/`.

**Contoh ide kata kunci untuk mahasiswa Bisnis Digital** (daftar topik UAS yang lengkap ada di dokumen rubrik):

| Tema | Contoh kata kunci |
|---|---|
| E-commerce | Shopee, Tokopedia, TikTok Shop, Lazada, Blibli |
| Dompet digital | GoPay, OVO, DANA, ShopeePay |
| Kuliner viral | pilih 3–5 makanan/minuman yang sedang ramai di media sosial |
| Transportasi online | Gojek, Grab, Maxim |
| Belanja musiman | Harbolnas, promo 12.12, diskon Ramadan, THR |
| Produk lokal | beberapa merek lokal sejenis (sepatu, skincare, kopi) |

---

## 7. Cara Memakai Aplikasi

1. Klik **Buka File CSV...**, lalu pilih file dari Google Trends.
   Untuk mencoba, klik **Muat Contoh Data**.
2. Lihat tab **Ringkasan**: tabel per kata kunci dan kalimat temuan.
3. Lihat tab **Grafik Tren**, **Perbandingan**, dan **Per Bulan**.
   - Centang **Haluskan grafik tren** agar garis tidak terlalu naik-turun.
   - Toolbar di bawah grafik dipakai untuk zoom, geser, dan menyimpan gambar satu grafik.
4. Klik **Simpan Laporan...** dan pilih folder. Tiga file akan dibuat:
   - `nama_laporan.txt`: laporan teks
   - `nama_hasil_analisis.xlsx`: sheet *Ringkasan*, *Porsi Minat*, *Per Bulan*, *Data*
   - `nama_dashboard.png`: dashboard 3 grafik dalam satu gambar

---

## 8. Penjelasan Kode per Modul

Alur data aplikasi:

```
file CSV  ->  utilitas.baca_trends()  ->  DataFrame bersih
                                              |
                     +------------------------+------------------------+
                     v                        v                        v
              analisis.ringkasan()     grafik.figure_*()      laporan.simpan_semua()
              analisis.temuan()        (Matplotlib)           (TXT, Excel, PNG)
                     |                        |
                     +-----------> main.py (jendela tkinter) <---------+
```

| Modul | Fungsi penting | Tugasnya |
|---|---|---|
| `utilitas.py` | `baca_trends(nama_file)` | Mencari baris judul kolom, membuang baris keterangan di atasnya, mengubah `<1` menjadi 0.5, merapikan nama kolom `Shopee: (Indonesia)` menjadi `Shopee` |
| | `format_tanggal(t)` | Mengubah tanggal menjadi teks, misalnya `13 Des 2026` |
| `analisis.py` | `ringkasan(df)` | Tabel statistik per kata kunci |
| | `kemiringan_tren(nilai)` | Arah tren dengan regresi linear `np.polyfit` |
| | `porsi_minat(df)` | Persentase minat setiap kata kunci |
| | `rata_bergerak(df)` | Rata-rata bergerak 4 periode (`rolling`) |
| | `rata_per_bulan(df)` | Rata-rata per bulan (`groupby` per bulan) |
| | `temuan(df)` | Menyusun kalimat kesimpulan otomatis |
| `grafik.py` | `figure_tren`, `figure_perbandingan`, `figure_bulanan`, `figure_dashboard` | Membuat objek `Figure` Matplotlib |
| `laporan.py` | `teks_laporan(df)` | Laporan teks |
| | `simpan_semua(df, folder)` | Menyimpan TXT, Excel (`pd.ExcelWriter`), PNG |
| `main.py` | `class AplikasiTrends(tk.Tk)` | Jendela aplikasi: tombol, tab, tabel, dan grafik |
| | `jalankan_mode_teks()` | Versi tanpa jendela |

---

## 9. Materi Kuliah yang Dipakai

| Materi | Contoh di proyek |
|---|---|
| Variabel, `if`, `for` | `label_tren()`, perulangan setiap kata kunci di `ringkasan()` |
| List dan dictionary | `KOLOM_WAKTU`, `WARNA`, baris hasil `ringkasan()` berupa dictionary |
| Fungsi dan modul | 5 file `.py`, masing-masing punya satu tanggung jawab |
| Error handling | `try/except` saat membaca file dan menyimpan laporan |
| File processing | membaca CSV, menulis TXT, Excel, PNG |
| NumPy | `np.polyfit` untuk arah tren |
| Pandas | `read_csv`, `rolling`, `groupby`, `sort_values`, `ExcelWriter` |
| Matplotlib | grafik garis, batang, heatmap, dashboard |
| OOP dasar | `class AplikasiTrends` turunan dari `tk.Tk` |
| GUI (pengayaan) | tkinter: `Button`, `Notebook`, `Treeview`, `filedialog`, `messagebox` |

---

## 10. Ide Pengembangan

Panduan langkah demi langkah untuk mengubah tulisan, warna, tampilan dashboard, dan menambah fitur ada di file **`PANDUAN_MODIFIKASI.md`**.

Bisa dipakai sebagai tugas lanjutan atau fitur tambahan proyek:

1. **Data per wilayah.** Baca file `geoMap.csv` (kotak *Minat menurut subwilayah*) dan tampilkan 10 provinsi teratas.
2. **Pilih kata kunci.** Tambahkan kotak centang untuk menyembunyikan atau menampilkan kata kunci tertentu di grafik.
3. **Filter periode.** Tambahkan pilihan tanggal awal dan akhir.
4. **Deteksi lonjakan.** Tandai periode ketika minat naik lebih dari 50% dibanding periode sebelumnya, lalu hubungkan dengan peristiwa nyata (Ramadan, Harbolnas, berita viral).
5. **Bandingkan dua file.** Misalnya tahun 2025 dan 2026.
6. **Ekspor PDF.** Simpan dashboard sebagai PDF dengan `fig.savefig("laporan.pdf")`.

---

## 11. Membuat File .exe (Opsional)

Agar aplikasi bisa dijalankan di komputer yang belum terinstal Python (khusus Windows).

**Langkah yang disarankan: pakai virtual environment.** Dengan venv, hanya library yang dibutuhkan yang ikut dibundel, jadi prosesnya jauh lebih cepat dan ukuran file lebih kecil. Ini sangat penting jika di laptop terinstal **Anaconda**: tanpa venv, PyInstaller bisa ikut membundel ratusan library Anaconda sehingga prosesnya sangat lama.

Jalankan dari folder proyek:

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt pyinstaller
pyinstaller --onedir --windowed --name AnalisisTrends --add-data "data;data" main.py
```

- Proses ini memang **lama**: biasanya 3–10 menit, dan terminal akan menampilkan banyak tulisan `INFO: ...`. Itu normal. **Jangan ditutup.**
- Proses selesai jika muncul tulisan `Build complete!`.
- Hasilnya ada di `dist\AnalisisTrends\`. Jalankan `AnalisisTrends.exe` di dalam folder itu. Untuk dibagikan, zip seluruh folder `dist\AnalisisTrends`.

**Pilihan `--onefile`** (satu file .exe saja):

```bash
pyinstaller --onefile --windowed --name AnalisisTrends --add-data "data;data" main.py
```

Hasilnya `dist\AnalisisTrends.exe`. Proses build-nya lebih lama, dan aplikasi juga lebih lambat terbuka (10–30 detik) karena isinya diekstrak dulu setiap kali dijalankan.

**Jika proses tidak selesai lebih dari 20 menit:**
1. Tekan `Ctrl + C` untuk menghentikan.
2. Hapus folder `build`, `dist`, dan file `AnalisisTrends.spec`.
3. Ulangi memakai venv seperti di atas.
4. Matikan sementara pemindaian antivirus/Windows Defender untuk folder proyek. Antivirus sering memperlambat PyInstaller, dan kadang menandai file .exe hasil PyInstaller sebagai mencurigakan (*false positive*).

Di macOS/Linux, ganti `venv\Scripts\activate` menjadi `source venv/bin/activate` dan `"data;data"` menjadi `"data:data"`.

---

## 12. Masalah yang Sering Terjadi

| Pesan / gejala | Penyebab | Solusi |
|---|---|---|
| `Could not open requirements file: ... 'requirements.txt'` | Command Prompt tidak berada di folder aplikasi | Buka cmd dari *address bar* folder yang berisi `requirements.txt` (lihat bagian Instalasi), atau `pip install pandas numpy matplotlib openpyxl` |
| `'pip' is not recognized...` | pip belum masuk PATH | Pakai `py -m pip install -r requirements.txt` |
| PyInstaller berjalan sangat lama | Normal 3–10 menit; jauh lebih lama jika memakai Anaconda atau diperiksa antivirus | Lihat bagian 11: pakai venv dan `--onedir` |
| `'python' is not recognized...` | Python belum masuk PATH | Instal ulang Python dan centang **Add Python to PATH**, atau pakai perintah `py main.py` |
| `ModuleNotFoundError: No module named 'pandas'` | Library belum diinstal | Jalankan `pip install -r requirements.txt` |
| `No module named 'tkinter'` | tkinter belum ada (Linux) | `sudo apt install python3-tk`, atau pakai mode teks |
| "Format file tidak dikenali" | File bukan unduhan Google Trends, atau sudah diubah di Excel | Unduh ulang dari Google Trends. Jangan disimpan ulang dari Excel dengan format lain |
| Tidak bisa menyimpan laporan | File Excel hasil sedang terbuka | Tutup file Excel tersebut, lalu simpan lagi |
| Huruf/angka di grafik terpotong | Jendela terlalu kecil | Perbesar jendela aplikasi |

---

## 13. Catatan Data

- **Nilai Google Trends bersifat relatif (0–100).** 100 adalah titik minat tertinggi pada periode dan wilayah yang dipilih, bukan jumlah pencarian sebenarnya. Nilai `<1` berarti minat sangat kecil; aplikasi ini membacanya sebagai 0.5.
- **Nilai bergantung pada pilihan kata kunci.** Hasil satu unduhan hanya bisa dibandingkan dengan kata kunci di file yang sama. Mengganti salah satu kata kunci akan mengubah skala semua nilai.
- **File di folder `data/` adalah data contoh fiktif** yang dibuat menyerupai format Google Trends, hanya untuk mencoba aplikasi. Untuk tugas dan proyek, unduh data asli dari https://trends.google.com dan cantumkan sumber, wilayah, serta periodenya di laporan.

---

*Pemrograman Python (Basic Programming) - Program Studi Bisnis Digital*
