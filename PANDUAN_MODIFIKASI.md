# Panduan Mengubah Kode Aplikasi Analisis Google Trends

Panduan ini menjelaskan bagian kode yang bisa diubah: tulisan, warna, ukuran, tampilan dashboard, jenis grafik, sampai menambah fitur baru. Setiap perubahan ditulis dalam bentuk **"cari kode ini, ganti menjadi ini"**.

Tingkat kesulitan:
- **Level 1 (mudah):** cukup mengganti teks atau angka.
- **Level 2 (sedang):** mengubah susunan atau jenis grafik.
- **Level 3 (tantangan):** menambah fitur baru.

---

## Daftar Isi
- [A. Sebelum Mengubah Kode](#a-sebelum-mengubah-kode)
- [B. Peta File: Ubah Apa di Mana](#b-peta-file-ubah-apa-di-mana)
- [C. Level 1: Tulisan, Warna, Ukuran](#c-level-1-tulisan-warna-ukuran)
- [D. Level 2: Tampilan Grafik dan Dashboard](#d-level-2-tampilan-grafik-dan-dashboard)
- [E. Level 2: Aturan Analisis dan Laporan](#e-level-2-aturan-analisis-dan-laporan)
- [F. Level 3: Menambah Fitur Baru](#f-level-3-menambah-fitur-baru)
- [G. Setelah Mengubah Kode](#g-setelah-mengubah-kode)
- [H. Error yang Sering Muncul Saat Mengedit](#h-error-yang-sering-muncul-saat-mengedit)
- [I. Daftar Latihan untuk Mahasiswa](#i-daftar-latihan-untuk-mahasiswa)
- [Lampiran: Referensi Warna](#lampiran-referensi-warna)

---

## A. Sebelum Mengubah Kode

1. **Buat cadangan.** Salin seluruh folder `trends_app` menjadi `trends_app_asli`. Kalau ada yang rusak, salin kembali file dari folder cadangan.
2. **Buka file dengan editor kode**, sebaiknya **VS Code** (gratis). Notepad juga bisa, tetapi tidak menandai kesalahan penulisan.
3. **Cari kode dengan `Ctrl + F`.** Panduan ini menyebut teks yang perlu dicari, bukan nomor baris, karena nomor baris bisa bergeser setelah kode diubah.
4. **Ubah satu hal, lalu jalankan.** Setiap selesai mengubah satu bagian, simpan (`Ctrl + S`) dan jalankan `python main.py`. Jika error, Anda langsung tahu penyebabnya.
5. **Jaga indentasi (spasi di awal baris).** Python memakai spasi untuk menandai blok kode. Baris baru harus sejajar dengan baris di atas atau bawahnya.

---

## B. Peta File: Ubah Apa di Mana

| Ingin mengubah | File | Cari teks ini |
|---|---|---|
| Nama aplikasi (judul jendela) | `main.py` | `NAMA_APLIKASI =` |
| Ukuran jendela | `main.py` | `self.geometry(` |
| Tulisan tombol | `main.py` | `ttk.Button(bar, text=` |
| Nama tab | `main.py` | `self.tab.add(` |
| Isi jendela Bantuan | `main.py` | `def bantuan` |
| Warna garis/batang setiap kata kunci | `grafik.py` | `WARNA = [` |
| Judul grafik | `grafik.py` | `ax.set_title(` |
| Warna peta panas (heatmap) | `grafik.py` | `cmap="Blues"` |
| Susunan dashboard | `grafik.py` | `def figure_dashboard` |
| Judul dashboard | `grafik.py` | `judul="Dashboard Analisis Google Trends"` |
| Batas Naik/Turun/Stabil | `analisis.py` | `def label_tren` |
| Panjang rata-rata bergerak | `analisis.py` | `def rata_bergerak` |
| Kalimat temuan otomatis | `analisis.py` | `def temuan` |
| Judul dan isi laporan TXT | `laporan.py` | `def teks_laporan` |
| Kualitas gambar PNG | `laporan.py` | `dpi=120` |
| Nilai untuk `<1` | `utilitas.py` | `return 0.5` |

---

## C. Level 1: Tulisan, Warna, Ukuran

### C1. Mengganti nama aplikasi
**File:** `main.py`
```python
NAMA_APLIKASI = "Analisis Google Trends"
```
Ganti menjadi, misalnya:
```python
NAMA_APLIKASI = "TrendScope - Ayu Lestari"
```
Nama ini muncul di judul jendela dan di judul semua kotak pesan.

### C2. Mengganti tulisan tombol
**File:** `main.py`, di dalam `def buat_toolbar`
```python
ttk.Button(bar, text="Buka File CSV...", command=self.buka_file).pack(side="left")
```
Ganti hanya bagian `text="..."`:
```python
ttk.Button(bar, text="Pilih Data", command=self.buka_file).pack(side="left")
```
> Jangan ubah bagian `command=self.buka_file`. Bagian itu menentukan apa yang terjadi saat tombol diklik.

### C3. Mengganti nama tab
**File:** `main.py`, di dalam `def buat_tab`
```python
self.tab.add(self.tab_tren, text="Grafik Tren")
```
Ganti menjadi:
```python
self.tab.add(self.tab_tren, text="Tren Mingguan")
```

### C4. Mengubah ukuran jendela
**File:** `main.py`
```python
self.geometry("1150x740")     # lebar x tinggi saat pertama dibuka (piksel)
self.minsize(900, 600)        # ukuran terkecil yang diizinkan
```
Contoh untuk laptop berlayar kecil:
```python
self.geometry("1000x650")
```
Agar jendela langsung penuh layar (Windows), tambahkan baris ini di bawah `self.minsize(...)`:
```python
self.state("zoomed")
```

### C5. Mengganti warna setiap kata kunci
**File:** `grafik.py`
```python
WARNA = ["#2F5E93", "#E07B39", "#3A9E6F", "#B5487E", "#8C6D1F"]
```
- Warna pertama untuk kata kunci pertama di file CSV, warna kedua untuk kata kunci kedua, dan seterusnya.
- Google Trends maksimal 5 kata kunci, jadi sediakan 5 warna.
- Warna bisa ditulis dengan kode hex (`"#FF5733"`) atau nama bahasa Inggris (`"red"`, `"orange"`, `"teal"`).

Contoh warna sesuai merek:
```python
WARNA = ["#EE4D2D", "#000000", "#42B549", "#0F146D", "#0095DA"]
#         Shopee     TikTok     Tokopedia  Lazada     Blibli
```
> Pastikan urutan kata kunci di Google Trends sama dengan urutan warnanya.

Pilihan warna lain ada di [Lampiran](#lampiran-referensi-warna).

### C6. Mengganti judul grafik
**File:** `grafik.py`. Cari setiap `ax.set_title(`:
```python
ax.set_title("Rata-rata Minat")
```
Ganti menjadi:
```python
ax.set_title("Rata-rata Minat Pencarian 2026", fontsize=13, fontweight="bold")
```
`fontsize` mengatur ukuran huruf dan `fontweight="bold"` membuat huruf tebal.

### C7. Mengganti judul dashboard (file PNG)
**File:** `grafik.py`
```python
def figure_dashboard(df, judul="Dashboard Analisis Google Trends"):
```
Ganti menjadi:
```python
def figure_dashboard(df, judul="Persaingan E-commerce Indonesia 2026"):
```

### C8. Mengganti warna peta panas (tab Per Bulan)
**File:** `grafik.py`
```python
gambar = ax.imshow(tabel.values, cmap="Blues", aspect="auto", vmin=0, vmax=100)
```
Ganti `"Blues"` dengan pilihan lain: `"Greens"`, `"Oranges"`, `"Purples"`, `"Reds"`, `"YlOrRd"` (kuning ke merah), `"viridis"`.

Pada baris di bawahnya ada aturan warna angka di dalam kotak:
```python
color="white" if nilai > 55 else "#222222")
```
Angka di atas 55 ditulis putih supaya terbaca di kotak gelap. Jika angka sulit dibaca setelah warna diganti, ubah angka `55`.

### C9. Mengganti warna latar kotak Temuan
**File:** `main.py`
```python
background="#F6F7F9", padx=10, pady=8)
```
Contoh: `background="#FFF8E1"` (krem) atau `background="white"`.

### C10. Mengubah isi jendela Bantuan
**File:** `main.py`, di dalam `def bantuan`. Ubah teks di antara tanda kutip. Setiap baris diakhiri `\n` (pindah baris). Contoh menambah nama pembuat:
```python
"Nilai Google Trends bersifat relatif (0-100), bukan jumlah pencarian.\n\n"
"Dibuat oleh: Ayu Lestari (NIM 2501001)")
```

---

## D. Level 2: Tampilan Grafik dan Dashboard

### D1. Mengubah susunan dashboard
**File:** `grafik.py`, fungsi `figure_dashboard`. Susunan awalnya:
```python
fig = Figure(figsize=(14, 9), dpi=100)
fig.suptitle(judul, fontsize=16, fontweight="bold")
gambar_tren(fig.add_subplot(2, 2, (1, 2)), df, halus=False)
gambar_rata_rata(fig.add_subplot(2, 2, 3), df)
gambar_bulanan(fig.add_subplot(2, 2, 4), df, fig)
```
Cara membaca `fig.add_subplot(baris, kolom, posisi)`:
- `(2, 2, ...)` artinya kanvas dibagi 2 baris × 2 kolom, dengan posisi 1 di kiri atas, 2 kanan atas, 3 kiri bawah, dan 4 kanan bawah.
- `(1, 2)` artinya grafik memakai posisi 1 **sampai** 2, sehingga satu grafik mengisi seluruh baris atas.

```
Susunan awal:            Pilihan A (4 grafik):     Pilihan B (bertumpuk):
+-------------------+    +---------+---------+     +-------------------+
|       Tren        |    |  Tren   |  Rata2  |     |       Tren        |
+---------+---------+    +---------+---------+     +-------------------+
|  Rata2  | Bulanan |    |  Porsi  | Bulanan |     |       Rata2       |
+---------+---------+    +---------+---------+     +-------------------+
                                                   |      Bulanan      |
                                                   +-------------------+
```

**Pilihan A: empat grafik 2 × 2.** Ganti 3 baris `gambar_...` dengan:
```python
gambar_tren(fig.add_subplot(2, 2, 1), df, halus=False)
gambar_rata_rata(fig.add_subplot(2, 2, 2), df)
gambar_porsi(fig.add_subplot(2, 2, 3), df)
gambar_bulanan(fig.add_subplot(2, 2, 4), df, fig)
```

**Pilihan B: tiga grafik bertumpuk ke bawah** (cocok untuk dicetak di kertas A4 tegak):
```python
fig = Figure(figsize=(10, 14), dpi=100)
fig.suptitle(judul, fontsize=16, fontweight="bold")
gambar_tren(fig.add_subplot(3, 1, 1), df, halus=False)
gambar_rata_rata(fig.add_subplot(3, 1, 2), df)
gambar_bulanan(fig.add_subplot(3, 1, 3), df, fig)
```

**Pilihan C: grafik tren yang sudah dihaluskan.** Ganti `halus=False` menjadi `halus=True`.

> `figsize=(lebar, tinggi)` dalam inci. Jika grafik terasa sempit atau tulisan bertumpuk, perbesar angkanya.

### D2. Mengganti grafik batang porsi menjadi diagram lingkaran (pie)
**File:** `grafik.py`

**Langkah 1:** tambahkan fungsi baru ini di bawah fungsi `gambar_porsi`:
```python
def gambar_pie(ax, df):
    porsi = porsi_minat(df)
    warna = warna_kata_kunci(df)
    ax.pie(porsi.values, labels=porsi.index, autopct="%.1f%%", startangle=90,
           colors=[warna[k] for k in porsi.index],
           wedgeprops={"edgecolor": "white", "linewidth": 2})
    ax.set_title("Porsi Minat dari Total")
```

**Langkah 2:** di fungsi `figure_perbandingan`, ganti:
```python
gambar_porsi(fig.add_subplot(122), df)
```
menjadi:
```python
gambar_pie(fig.add_subplot(122), df)
```

> Diagram lingkaran hanya cocok untuk sedikit kategori (2–5). Untuk membandingkan besar nilai yang mirip, grafik batang lebih mudah dibaca.

### D3. Garis grafik tren lebih tebal atau diberi titik
**File:** `grafik.py`, fungsi `gambar_tren`
```python
ax.plot(data["Tanggal"], data[kata], label=kata, color=warna[kata], linewidth=2)
```
Contoh perubahan:
```python
ax.plot(data["Tanggal"], data[kata], label=kata, color=warna[kata],
        linewidth=3, marker="o", markersize=4)
```
Pilihan `marker`: `"o"` (bulat), `"s"` (kotak), `"^"` (segitiga). Pilihan `linestyle`: `"-"` (garis), `"--"` (putus-putus), `":"` (titik-titik).

### D4. Memindahkan letak legenda
**File:** `grafik.py`, fungsi `gambar_tren`
```python
ax.legend(frameon=False, ncol=min(5, len(daftar_kata_kunci(df))), loc="upper left")
```
Ganti `loc="upper left"` dengan `"upper right"`, `"lower left"`, `"lower right"`, atau `"best"` (dipilih otomatis).

### D5. Grafik batang tegak (vertikal) untuk Rata-rata Minat
**File:** `grafik.py`, fungsi `gambar_rata_rata`. Ganti seluruh isi fungsinya dengan:
```python
def gambar_rata_rata(ax, df):
    ring = ringkasan(df)
    warna = warna_kata_kunci(df)
    batang = ax.bar(ring["Kata Kunci"], ring["Rata-rata"],
                    color=[warna[k] for k in ring["Kata Kunci"]])
    ax.bar_label(batang, fmt="%.1f", padding=3)
    ax.set_title("Rata-rata Minat")
    ax.set_ylabel("Minat relatif (0-100)")
    ax.set_ylim(0, max(ring["Rata-rata"].max() * 1.15, 1))
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
```
Perbedaannya: `barh` menjadi `bar`, `set_xlabel` menjadi `set_ylabel`, dan `set_xlim` menjadi `set_ylim`.

### D6. Mengganti jenis huruf di semua grafik
**File:** `grafik.py`. Tambahkan dua baris ini di bawah baris-baris `import` paling atas:
```python
import matplotlib
matplotlib.rcParams["font.family"] = "Arial"
```
Pilihan lain yang ada di Windows: `"Calibri"`, `"Segoe UI"`, `"Times New Roman"`, `"Verdana"`.

### D7. Mengganti tema tombol dan tampilan jendela
**File:** `main.py`, di dalam `def __init__`. Tambahkan dua baris ini tepat di bawah `self.minsize(900, 600)`:
```python
gaya = ttk.Style(self)
gaya.theme_use("clam")
```
Pilihan tema: `"clam"`, `"alt"`, `"default"`, `"classic"`. Di Windows juga ada `"vista"` dan `"winnative"`.

Untuk mengubah ukuran dan jenis huruf semua tombol sekaligus, tambahkan di bawahnya:
```python
gaya.configure("TButton", font=("Segoe UI", 10, "bold"), padding=6)
```

---

## E. Level 2: Aturan Analisis dan Laporan

### E1. Batas tren Naik/Turun/Stabil
**File:** `analisis.py`
```python
def label_tren(miring, batas=0.1):
```
`batas` adalah kemiringan minimal agar tren dianggap naik atau turun (satuan: poin per periode). Jika terlalu banyak kata kunci berlabel Naik/Turun padahal grafiknya datar, perbesar angkanya, misalnya `batas=0.3`.

### E2. Panjang rata-rata bergerak
**File:** `analisis.py`
```python
def rata_bergerak(df, jendela=4):
```
Ganti `4` menjadi `8` agar garis lebih halus.

> Setelah mengubah angka ini, perbarui juga tulisan "4 periode" di dua tempat supaya tetap sesuai: di `grafik.py` (cari `rata-rata 4 periode`) dan di `main.py` (cari `Haluskan grafik tren`).

### E3. Menambah kalimat temuan otomatis
**File:** `analisis.py`, fungsi `temuan`. Tambahkan sebelum baris `return kalimat`:
```python
    terendah = ring.iloc[-1]
    kalimat.append(f"Kata kunci yang paling jarang dicari adalah {terendah['Kata Kunci']} "
                   f"dengan rata-rata {terendah['Rata-rata']}.")
```
Perhatikan 4 spasi di awal baris. Kalimat baru akan muncul di tab Ringkasan dan di laporan TXT.

### E4. Mengubah judul dan isi laporan TXT
**File:** `laporan.py`, fungsi `teks_laporan`
```python
"LAPORAN ANALISIS GOOGLE TRENDS",
```
Contoh menambah identitas pembuat, sisipkan di bawah baris `f"Dibuat      : ..."`:
```python
"Disusun oleh: Ayu Lestari - 2501001 - Bisnis Digital",
```
Setiap baris laporan adalah satu item di dalam list `baris = [ ... ]`, diakhiri koma.

### E5. Kualitas gambar dashboard
**File:** `laporan.py`
```python
fig.savefig(path_png, dpi=120, bbox_inches="tight")
```
Gunakan `dpi=200` atau `dpi=300` untuk dicetak atau dimasukkan ke laporan. Ukuran filenya akan lebih besar.

Untuk menyimpan dalam format PDF juga, tambahkan baris di bawahnya:
```python
fig.savefig(path_png.replace(".png", ".pdf"), bbox_inches="tight")
```

### E6. Nilai untuk `<1`
**File:** `utilitas.py`, fungsi `ke_angka`
```python
if nilai == "<1":
    return 0.5
```
Ganti `0.5` menjadi `0` jika minat yang sangat kecil ingin dianggap nol.

---

## F. Level 3: Menambah Fitur Baru

### F1. Menambah tab "Dashboard" di jendela aplikasi
**File:** `main.py`

**Langkah 1:** tambahkan `figure_dashboard` pada baris import di bagian atas:
```python
from grafik import figure_tren, figure_perbandingan, figure_bulanan, figure_dashboard
```

**Langkah 2:** di `def buat_tab`, tambahkan di bawah baris `self.tab.add(self.tab_bulanan, text="Per Bulan")`:
```python
            self.tab_dashboard = ttk.Frame(self.tab)
            self.tab.add(self.tab_dashboard, text="Dashboard")
```

**Langkah 3:** di `def perbarui_semua`, tambahkan di bawah baris `self.tampilkan_figure(self.tab_bulanan, figure_bulanan(df))`:
```python
            self.tampilkan_figure(self.tab_dashboard, figure_dashboard(df))
```

### F2. Menambah tombol "Keluar"
**File:** `main.py`, di dalam `def buat_toolbar`, tambahkan di bawah baris tombol Bantuan:
```python
            ttk.Button(bar, text="Keluar", command=self.keluar).pack(side="right", padx=6)
```
Fungsi `keluar` sudah ada, jadi tombol ini langsung berfungsi.

### F3. Mengganti file contoh yang dimuat
**File:** `main.py`, fungsi `buka_contoh`
```python
contoh = os.path.join(FOLDER_DATA, "contoh_ecommerce_2026.csv")
```
Ganti dengan nama file lain di folder `data/`, misalnya `"contoh_kuliner_2026.csv"` atau file Google Trends milik Anda.

### F4. Langsung memuat contoh data saat aplikasi dibuka
**File:** `main.py`, di bagian bawah fungsi `jalankan_gui`
```python
    app = AplikasiTrends()
    if file_awal:
        app.after(100, lambda: app.muat(file_awal))
```
Ganti menjadi:
```python
    app = AplikasiTrends()
    if file_awal:
        app.after(100, lambda: app.muat(file_awal))
    else:
        app.after(100, app.buka_contoh)
```

### F5. Ide fitur lanjutan (tanpa contoh kode)
Cocok sebagai tantangan bagi yang sudah lancar:
1. **Kotak centang per kata kunci** untuk menyembunyikan atau menampilkan garis tertentu di grafik tren.
2. **Pilihan periode** (tanggal awal–akhir) dengan `ttk.Combobox`.
3. **Membaca file `geoMap.csv`** (minat per provinsi) dan menampilkan grafik batang 10 provinsi teratas.
4. **Penanda lonjakan:** beri titik merah pada periode yang naik lebih dari 50% dibanding periode sebelumnya.
5. **Membandingkan dua file**, misalnya tahun 2025 dan 2026.

---

## G. Setelah Mengubah Kode

1. Simpan semua file (`Ctrl + S`).
2. Jalankan dari Command Prompt di folder proyek:
   ```
   python main.py
   ```
3. Periksa bagian yang diubah: klik **Muat Contoh Data**, buka setiap tab, lalu coba **Simpan Laporan...**.
4. Jika ingin membuat ulang file `.exe`:
   1. Hapus folder `build`, `dist`, dan file `AnalisisTrends.spec`.
   2. Jalankan lagi perintah PyInstaller (lihat README bagian 11).
   3. Jika nama aplikasi diganti, ganti juga `--name AnalisisTrends`, misalnya `--name TrendScope`.

---

## H. Error yang Sering Muncul Saat Mengedit

Saat error muncul, baca **baris paling bawah** pesan error. Baris itu menyebut jenis error, nama file, dan nomor barisnya.

| Pesan error | Artinya | Cara memperbaiki |
|---|---|---|
| `IndentationError: unexpected indent` | Spasi di awal baris tidak sejajar | Samakan spasi dengan baris di atasnya. Gunakan spasi, jangan Tab |
| `SyntaxError: unterminated string literal` | Tanda kutip tidak berpasangan | Pastikan setiap `"` punya pasangan penutup |
| `SyntaxError: '(' was never closed` | Kurung tidak ditutup | Hitung `(` dan `)`, jumlahnya harus sama |
| `SyntaxError: invalid syntax. Perhaps you forgot a comma?` | Lupa koma di dalam list atau di antara argumen | Tambahkan koma, misalnya di antara warna di `WARNA` |
| `NameError: name 'figure_dashboard' is not defined` | Fungsi dipakai tetapi belum di-import | Tambahkan namanya di baris `from grafik import ...` |
| `ValueError: '#12345' is not a valid value for color` | Kode warna salah | Kode hex harus `#` + 6 karakter (0–9, A–F), misalnya `#123456` |
| `ValueError: 'Blue' is not a valid value for cmap. Did you mean ...` | Nama colormap salah | Perhatikan huruf besar-kecil: `"Blues"`, bukan `"Blue"` atau `"blues"` |
| `AttributeError: 'AplikasiTrends' object has no attribute 'tab_dashboard'` | Tab dipakai sebelum dibuat | Pastikan Langkah 2 pada F1 sudah dikerjakan |
| Aplikasi tidak berubah setelah diedit | File belum disimpan, atau yang dijalankan `.exe` lama | Simpan file, jalankan `python main.py`, atau build ulang `.exe` |

---

## I. Daftar Latihan untuk Mahasiswa

Bisa dipakai sebagai tugas bertahap. Setiap mahasiswa mengumpulkan kode yang sudah diubah, tangkapan layar aplikasi, dan file `dashboard.png`.

| No | Latihan | Level | Bagian panduan |
|---|---|---|---|
| 1 | Ganti nama aplikasi dengan nama aplikasi dan nama Anda | 1 | C1 |
| 2 | Ganti warna kata kunci sesuai warna merek yang dianalisis | 1 | C5 |
| 3 | Ganti semua judul grafik agar sesuai topik Anda | 1 | C6, C7 |
| 4 | Ganti warna peta panas dan warna kotak Temuan | 1 | C8, C9 |
| 5 | Ubah dashboard menjadi 4 grafik (Pilihan A) | 2 | D1 |
| 6 | Ganti grafik porsi menjadi diagram lingkaran | 2 | D2 |
| 7 | Beri titik pada garis tren dan pindahkan legenda | 2 | D3, D4 |
| 8 | Tambahkan nama, NIM, dan topik di laporan TXT | 2 | E4 |
| 9 | Tambahkan satu kalimat temuan baru | 2 | E3 |
| 10 | Tambahkan tab Dashboard dan tombol Keluar | 3 | F1, F2 |
| 11 | Kerjakan satu ide fitur lanjutan | 3 | F5 |

---

## Lampiran: Referensi Warna

**Kode warna siap pakai**

| Warna | Kode | Warna | Kode |
|---|---|---|---|
| Biru tua | `#2F5E93` | Merah | `#D64545` |
| Biru muda | `#4A90D9` | Oranye | `#E07B39` |
| Hijau | `#3A9E6F` | Kuning tua | `#D4A017` |
| Tosca | `#1A9E9E` | Ungu | `#7B4FA6` |
| Merah muda | `#B5487E` | Cokelat | `#8C6D1F` |
| Abu-abu | `#6B7280` | Hitam | `#222222` |

**Set warna siap pakai** (salin ke `WARNA = [...]`)
```python
# Cerah
WARNA = ["#4A90D9", "#F5A623", "#7ED321", "#D0021B", "#9013FE"]
# Lembut (pastel)
WARNA = ["#8FB8DE", "#F4B183", "#A9D18E", "#E6A0C4", "#C9B79C"]
# Satu warna bertingkat (biru)
WARNA = ["#08306B", "#2171B5", "#4292C6", "#6BAED6", "#9ECAE1"]
```

Untuk mencari kode warna lain, ketik **"color picker"** di Google, pilih warnanya, lalu salin kode HEX-nya.

**Pilihan `cmap` untuk peta panas:** `Blues`, `Greens`, `Oranges`, `Purples`, `Reds`, `Greys`, `YlOrRd`, `YlGnBu`, `viridis`, `magma`.
