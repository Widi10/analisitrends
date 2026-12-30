"""
main.py
Aplikasi Desktop Analisis Google Trends
Mata Kuliah Pemrograman Python (Basic Programming)

Cara menjalankan:
    python main.py                      -> membuka jendela aplikasi
    python main.py data/file.csv        -> membuka aplikasi dan langsung memuat file
    python main.py --teks data/file.csv -> tanpa jendela, laporan dicetak di terminal
"""
import os
import sys

from utilitas import baca_trends, daftar_kata_kunci, format_tanggal
from analisis import ringkasan, temuan
from grafik import figure_tren, figure_perbandingan, figure_bulanan
from laporan import teks_laporan, simpan_semua

NAMA_APLIKASI = "Analisis Google Trends"
if getattr(sys, "frozen", False):
    # Dijalankan sebagai file .exe (PyInstaller): data contoh ikut dibundel di folder sementara,
    # sedangkan hasil disimpan di samping file .exe agar tidak hilang.
    FOLDER_APLIKASI = os.path.dirname(sys.executable)
    FOLDER_DATA = os.path.join(getattr(sys, "_MEIPASS", FOLDER_APLIKASI), "data")
else:
    FOLDER_APLIKASI = os.path.dirname(os.path.abspath(__file__))
    FOLDER_DATA = os.path.join(FOLDER_APLIKASI, "data")
FOLDER_HASIL = os.path.join(FOLDER_APLIKASI, "hasil")


# =============================================================================
# MODE TEKS (tanpa jendela)
# =============================================================================
def jalankan_mode_teks(nama_file):
    try:
        df = baca_trends(nama_file)
    except (FileNotFoundError, ValueError) as e:
        print("Gagal membaca file:", e)
        return 1
    print(teks_laporan(df, os.path.basename(nama_file)))
    file_dibuat = simpan_semua(df, FOLDER_HASIL, os.path.basename(nama_file))
    print("\nFile hasil:")
    for path in file_dibuat:
        print("  -", path)
    return 0


# =============================================================================
# MODE JENDELA (GUI tkinter)
# =============================================================================
def jalankan_gui(file_awal=None):
    import tkinter as tk
    from tkinter import ttk, filedialog, messagebox
    from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk

    class AplikasiTrends(tk.Tk):
        def __init__(self):
            super().__init__()
            self.title(NAMA_APLIKASI)
            self.geometry("1150x740")
            self.minsize(900, 600)

            self.df = None              # data yang sedang dibuka
            self.nama_file = ""
            self.halus = tk.BooleanVar(value=False)
            self.status = tk.StringVar(value="Buka file CSV dari Google Trends untuk memulai.")

            self.buat_toolbar()
            # status bar dipasang sebelum tab agar tetap terlihat saat jendela dikecilkan
            ttk.Label(self, textvariable=self.status, anchor="w", relief="sunken",
                      padding=(8, 3)).pack(side="bottom", fill="x")
            self.buat_tab()
            self.protocol("WM_DELETE_WINDOW", self.keluar)

        # ---------- tampilan ----------
        def buat_toolbar(self):
            bar = ttk.Frame(self, padding=(8, 8, 8, 4))
            bar.pack(side="top", fill="x")
            ttk.Button(bar, text="Buka File CSV...", command=self.buka_file).pack(side="left")
            ttk.Button(bar, text="Muat Contoh Data", command=self.buka_contoh).pack(side="left", padx=6)
            ttk.Button(bar, text="Simpan Laporan...", command=self.simpan).pack(side="left")
            ttk.Checkbutton(bar, text="Haluskan grafik tren (rata-rata 4 periode)",
                            variable=self.halus, command=self.perbarui_tren).pack(side="left", padx=16)
            ttk.Button(bar, text="Bantuan", command=self.bantuan).pack(side="right")
            self.label_file = ttk.Label(self, text="Belum ada file dibuka", padding=(10, 0),
                                        font=("TkDefaultFont", 10, "bold"))
            self.label_file.pack(side="top", anchor="w")

        def buat_tab(self):
            self.tab = ttk.Notebook(self)
            self.tab.pack(fill="both", expand=True, padx=8, pady=6)

            # Tab 1: ringkasan
            self.tab_ringkasan = ttk.Frame(self.tab, padding=8)
            self.tab.add(self.tab_ringkasan, text="Ringkasan")
            kolom = ("kata", "rata", "puncak", "tgl", "rendah", "ubah", "tren")
            judul = ("Kata Kunci", "Rata-rata", "Tertinggi", "Tanggal Puncak",
                     "Terendah", "Perubahan (%)", "Tren")
            self.tabel_ringkasan = ttk.Treeview(self.tab_ringkasan, columns=kolom,
                                                show="headings", height=6)
            for k, j in zip(kolom, judul):
                self.tabel_ringkasan.heading(k, text=j)
                self.tabel_ringkasan.column(k, width=130, anchor="center")
            self.tabel_ringkasan.column("kata", width=180, anchor="w")
            self.tabel_ringkasan.pack(fill="x")
            ttk.Label(self.tab_ringkasan, text="Temuan", font=("TkDefaultFont", 11, "bold"),
                      padding=(0, 12, 0, 4)).pack(anchor="w")
            self.kotak_temuan = tk.Text(self.tab_ringkasan, height=12, wrap="word",
                                        font=("TkDefaultFont", 11), relief="flat",
                                        background="#F6F7F9", padx=10, pady=8)
            self.kotak_temuan.pack(fill="both", expand=True)
            self.tulis_temuan(["Belum ada data.",
                               "Klik 'Buka File CSV...' untuk memilih file dari Google Trends, "
                               "atau 'Muat Contoh Data' untuk mencoba aplikasi."])

            # Tab 2-4: grafik
            self.tab_tren = ttk.Frame(self.tab)
            self.tab_banding = ttk.Frame(self.tab)
            self.tab_bulanan = ttk.Frame(self.tab)
            self.tab.add(self.tab_tren, text="Grafik Tren")
            self.tab.add(self.tab_banding, text="Perbandingan")
            self.tab.add(self.tab_bulanan, text="Per Bulan")

            # Tab 5: data mentah
            self.tab_data = ttk.Frame(self.tab, padding=8)
            self.tab.add(self.tab_data, text="Data")
            self.tabel_data = ttk.Treeview(self.tab_data, show="headings")
            gulir = ttk.Scrollbar(self.tab_data, orient="vertical", command=self.tabel_data.yview)
            self.tabel_data.configure(yscrollcommand=gulir.set)
            gulir.pack(side="right", fill="y")
            self.tabel_data.pack(fill="both", expand=True)

        def tulis_temuan(self, kalimat_kalimat):
            self.kotak_temuan.configure(state="normal")
            self.kotak_temuan.delete("1.0", "end")
            for kalimat in kalimat_kalimat:
                self.kotak_temuan.insert("end", "- " + kalimat + "\n\n")
            self.kotak_temuan.configure(state="disabled")

        def tampilkan_figure(self, frame, fig):
            for anak in frame.winfo_children():
                anak.destroy()
            kanvas = FigureCanvasTkAgg(fig, master=frame)
            kanvas.draw()
            alat = NavigationToolbar2Tk(kanvas, frame, pack_toolbar=False)
            alat.update()
            alat.pack(side="bottom", fill="x")
            kanvas.get_tk_widget().pack(fill="both", expand=True)

        # ---------- aksi ----------
        def buka_file(self):
            path = filedialog.askopenfilename(
                title="Pilih file CSV dari Google Trends",
                initialdir=FOLDER_DATA if os.path.isdir(FOLDER_DATA) else os.path.expanduser("~"),
                filetypes=[("File CSV", "*.csv"), ("Semua file", "*.*")])
            if path:
                self.muat(path)

        def buka_contoh(self):
            contoh = os.path.join(FOLDER_DATA, "contoh_ecommerce_2026.csv")
            if os.path.exists(contoh):
                self.muat(contoh)
            else:
                messagebox.showwarning(NAMA_APLIKASI, f"File contoh tidak ditemukan:\n{contoh}")

        def muat(self, path):
            try:
                df = baca_trends(path)
            except (FileNotFoundError, ValueError) as e:
                messagebox.showerror(NAMA_APLIKASI, str(e))
                return
            except Exception as e:
                messagebox.showerror(NAMA_APLIKASI, f"Terjadi kesalahan saat membaca file:\n{e}")
                return
            self.df = df
            self.nama_file = os.path.basename(path)
            self.label_file.configure(text=f"File: {self.nama_file}")
            self.perbarui_semua()
            self.status.set(f"{len(df)} periode, {len(daftar_kata_kunci(df))} kata kunci: "
                            f"{', '.join(daftar_kata_kunci(df))}")

        def perbarui_semua(self):
            df = self.df
            # tabel ringkasan
            self.tabel_ringkasan.delete(*self.tabel_ringkasan.get_children())
            for _, r in ringkasan(df).iterrows():
                self.tabel_ringkasan.insert("", "end", values=(
                    r["Kata Kunci"], r["Rata-rata"], r["Tertinggi"],
                    format_tanggal(r["Tanggal Puncak"]), r["Terendah"],
                    f"{r['Perubahan (%)']:+.1f}", r["Tren"]))
            self.tulis_temuan(temuan(df))
            # grafik
            self.perbarui_tren()
            self.tampilkan_figure(self.tab_banding, figure_perbandingan(df))
            self.tampilkan_figure(self.tab_bulanan, figure_bulanan(df))
            # tabel data
            kolom = list(df.columns)
            self.tabel_data.delete(*self.tabel_data.get_children())
            self.tabel_data.configure(columns=kolom)
            for k in kolom:
                self.tabel_data.heading(k, text=k)
                self.tabel_data.column(k, width=120, anchor="center")
            for _, baris in df.iterrows():
                nilai = [format_tanggal(baris["Tanggal"])] + [baris[k] for k in kolom[1:]]
                self.tabel_data.insert("", "end", values=nilai)

        def perbarui_tren(self):
            if self.df is not None:
                self.tampilkan_figure(self.tab_tren, figure_tren(self.df, self.halus.get()))

        def simpan(self):
            if self.df is None:
                messagebox.showinfo(NAMA_APLIKASI, "Buka file data terlebih dahulu.")
                return
            folder = filedialog.askdirectory(title="Pilih folder untuk menyimpan laporan",
                                             initialdir=FOLDER_APLIKASI)
            if not folder:
                return
            try:
                file_dibuat = simpan_semua(self.df, folder, self.nama_file)
            except PermissionError:
                messagebox.showerror(NAMA_APLIKASI, "Tidak bisa menyimpan. Tutup file Excel hasil "
                                                    "yang sedang terbuka, lalu coba lagi.")
                return
            daftar = "\n".join(os.path.basename(p) for p in file_dibuat)
            messagebox.showinfo(NAMA_APLIKASI, f"Laporan tersimpan di:\n{folder}\n\n{daftar}")
            self.status.set(f"Laporan tersimpan di {folder}")

        def bantuan(self):
            messagebox.showinfo(NAMA_APLIKASI,
                "Cara memakai:\n"
                "1. Buka trends.google.com, isi sampai 5 kata kunci, pilih wilayah dan periode.\n"
                "2. Pada bagian 'Minat seiring waktu', klik ikon unduh (CSV).\n"
                "3. Di aplikasi ini klik 'Buka File CSV...' dan pilih file tersebut.\n"
                "4. Lihat ringkasan dan grafik di setiap tab.\n"
                "5. Klik 'Simpan Laporan...' untuk menyimpan TXT, Excel, dan PNG.\n\n"
                "Nilai Google Trends bersifat relatif (0-100), bukan jumlah pencarian.")

        def keluar(self):
            self.quit()
            self.destroy()

    app = AplikasiTrends()
    if file_awal:
        app.after(100, lambda: app.muat(file_awal))
    app.mainloop()


# =============================================================================
if __name__ == "__main__":
    argumen = sys.argv[1:]
    if argumen and argumen[0] == "--teks":
        if len(argumen) < 2:
            print("Pemakaian: python main.py --teks nama_file.csv")
            sys.exit(1)
        sys.exit(jalankan_mode_teks(argumen[1]))
    try:
        jalankan_gui(argumen[0] if argumen else None)
    except ImportError as e:
        print("Tampilan jendela tidak bisa dibuka:", e)
        print("Di Linux, pasang dulu: sudo apt install python3-tk")
        print("Atau jalankan mode teks: python main.py --teks data/contoh_ecommerce_2026.csv")
        sys.exit(1)
