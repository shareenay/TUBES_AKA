"""Antar muka utama (menu terminal)."""
import time  # untuk mengukur waktu satu kali jalan

from . import bench  # modul benchmark
from .chart import print_chart, save_plot  # grafik terminal dan PNG
from .format import format_ns  # pemformat waktu
from .iterative import iterative  # algoritma iteratif
from .pascal import MAX_ROWS, print_pascal  # segitiga Pascal
from .recursive import recursive_count  # rekursif + penghitung panggilan
from .table import print_table  # tabel hasil

ITER, REC, BOTH = 1, 2, 3  # kode pilihan algoritma


class App:  # kelas utama yang menyimpan status dan menu aplikasi
    def __init__(self, color: bool = True):  # konstruktor
        self.color = color  # apakah memakai warna ANSI
        self.rec_limit = 3_000_000  # batas jumlah panggilan rekursif (agar tidak terlalu lama)
        self.last = []  # hasil benchmark terakhir (untuk CSV/PNG)
        self.eof = False  # True jika input habis (stdin ditutup)

    # ---------- input helper ----------
    def ask(self, prompt: str) -> str:  # tanya teks ke user
        try:  # tangani input habis
            return input(prompt).strip()  # baca satu baris, buang spasi tepi
        except EOFError:  # tidak ada input lagi
            self.eof = True  # tandai agar loop menu berhenti
            return ""  # kembalikan kosong

    def ask_str(self, prompt: str, default: str) -> str:  # tanya teks dengan nilai default
        return self.ask(f"{prompt} [{default}]: ") or default  # jika kosong (Enter) pakai default

    def ask_int(self, prompt: str, default: int) -> int:  # tanya angka dengan nilai default
        s = self.ask(f"{prompt} [{default}]: ")  # baca jawaban
        if not s:  # user langsung Enter
            return default  # pakai default
        try:  # coba ubah ke integer
            return int(s)  # sukses
        except ValueError:  # bukan angka
            print("Input tidak valid, memakai nilai default.")  # beri tahu user
            return default  # pakai default

    def choose_algo(self) -> int:  # pilih algoritma
        print("Algoritma: 1) Iteratif   2) Rekursif   3) Keduanya")  # tampilkan opsi
        c = self.ask_int("Pilihan", 3)  # baca pilihan (default keduanya)
        return c if c in (ITER, REC) else BOTH  # selain 1 atau 2 dianggap keduanya

    # ---------- tampilan ----------
    @staticmethod  # tidak butuh self
    def banner() -> None:  # judul aplikasi
        print("=" * 62)  # garis atas
        print("  KOEFISIEN BINOMIAL C(n,k): ITERATIF vs REKURSIF")  # judul
        print("  Berapa cara memilih k item dari n item (urutan tidak penting)")  # penjelasan masalah
        print("  Contoh: memilih 3 panitia dari 10 orang  ->  C(10,3) = 120")  # contoh kasus
        print("=" * 62)  # garis bawah

    @staticmethod  # tidak butuh self
    def menu() -> None:  # tampilkan daftar menu
        print()  # baris kosong
        print("[1] Hitung satu nilai C(n,k)   (pilih iteratif / rekursif)")  # menu 1
        print("[2] Segitiga Pascal            (visualisasi terminal)")  # menu 2
        print("[3] Benchmark running time     (tabel + grafik)")  # menu 3
        print("[4] Ekspor hasil benchmark terakhir ke CSV")  # menu 4
        print("[5] Simpan grafik PNG          (butuh matplotlib)")  # menu 5
        print("[6] Pengaturan batas rekursif")  # menu 6
        print("[0] Keluar")  # keluar

    # ---------- menu ----------
    def single(self) -> None:  # menu 1: hitung satu nilai
        print("\n== Hitung satu nilai C(n,k) ==")  # judul
        n = self.ask_int("n (jumlah item)", 10)  # input n
        k = self.ask_int("k (item yang dipilih)", 3)  # input k
        if n < 0 or k < 0 or k > n:  # validasi syarat
            print("Syarat: 0 <= k <= n.")  # pesan salah
            return  # kembali ke menu
        choice = self.choose_algo()  # pilih algoritma
        print(f"\nMemilih {k} dari {n} item (urutan tidak penting)")  # ringkas masalah
        if choice != REC:  # iteratif dipilih (1 atau 3)
            t0 = time.perf_counter_ns()  # waktu mulai
            v = iterative(n, k)  # hitung secara iteratif
            el = time.perf_counter_ns() - t0  # lama eksekusi
            print(f"Iteratif : C({n},{k}) = {v}   ({format_ns(el)}, sekali jalan)")  # tampilkan hasil
        if choice != ITER:  # rekursif dipilih (2 atau 3)
            if 2 * iterative(n, k) - 1 > self.rec_limit:  # estimasi panggilan terlalu besar
                print("Rekursif : dilewati (terlalu banyak panggilan). Ubah batas di menu 6.")  # info
            else:  # aman dijalankan
                t0 = time.perf_counter_ns()  # waktu mulai
                v, calls = recursive_count(n, k)  # hitung rekursif + jumlah panggilan
                el = time.perf_counter_ns() - t0  # lama eksekusi
                print(f"Rekursif : C({n},{k}) = {v}   ({format_ns(el)}, {calls} panggilan)")  # tampilkan hasil
        if n <= MAX_ROWS and self.ask("\nTampilkan segitiga Pascal? (y/n) [y]: ").lower() != "n":  # tawarkan visualisasi
            print_pascal(n, k, self.color)  # cetak segitiga dengan C(n,k) disorot

    def pascal(self) -> None:  # menu 2: segitiga Pascal
        print("\n== Segitiga Pascal ==")  # judul
        n = self.ask_int(f"Jumlah baris n (maks {MAX_ROWS})", 10)  # input jumlah baris
        if n < 0 or n > MAX_ROWS:  # di luar batas tampilan
            print(f"n harus 0..{MAX_ROWS} agar muat di terminal.")  # pesan
            return  # kembali
        k = self.ask_int("k yang disorot", n // 2)  # input k (default tengah)
        if k < 0 or k > n:  # validasi
            print("Syarat: 0 <= k <= n.")  # pesan
            return  # kembali
        print_pascal(n, k, self.color)  # cetak segitiga
        print(f"\nC({n},{k}) = {iterative(n, k)}")  # tampilkan nilainya

    def benchmark(self) -> None:  # menu 3: benchmark tabel + grafik
        print("\n== Benchmark running time ==")  # judul
        choice = self.choose_algo()  # pilih algoritma
        for i, (name, _) in enumerate(bench.SCENARIOS, 1):  # daftar skenario k
            print(f"  {i}) {name}")  # tampilkan nomor dan nama
        si = self.ask_int("Skenario k", 1) - 1  # pilihan user -> indeks list (mulai 0)
        if not 0 <= si < len(bench.SCENARIOS):  # indeks tidak valid
            si = 0  # pakai skenario pertama
        start = self.ask_int("Input size n awal", 2)  # n awal
        end = self.ask_int("Input size n akhir", 30)  # n akhir
        step = self.ask_int("Langkah", 2)  # selisih antar n
        if start < 0 or end < start:  # validasi rentang
            print("Rentang tidak valid.")  # pesan
            return  # kembali
        sizes = bench.make_sizes(start, end, step)  # buat daftar ukuran
        if len(sizes) > 500:  # terlalu banyak titik
            print("Maksimal 500 titik ukuran input.")  # pesan
            return  # kembali
        print(f"\nMengukur {len(sizes)} ukuran input (bisa beberapa detik)...\n")  # info proses
        do_iter, do_rec = choice != REC, choice != ITER  # flag algoritma yang dijalankan
        self.last = bench.run(sizes, bench.SCENARIOS[si][1], do_iter, do_rec, self.rec_limit)  # jalankan benchmark
        print_table(self.last)  # tampilkan tabel
        print()  # baris kosong
        print_chart(self.last, do_iter, do_rec)  # tampilkan grafik

    def export(self) -> None:  # menu 4: ekspor CSV
        if not self.last:  # belum ada hasil
            print("Belum ada hasil. Jalankan menu 3 dulu.")  # pesan
            return  # kembali
        path = self.ask_str("Nama file CSV", "hasil_benchmark.csv")  # nama file
        try:  # tangani error tulis file
            bench.write_csv(path, self.last)  # tulis CSV
            print("Tersimpan di", path)  # konfirmasi
        except OSError as e:  # gagal menulis
            print("Gagal menyimpan:", e)  # tampilkan penyebab

    def save_png(self) -> None:  # menu 5: simpan grafik PNG
        if not self.last:  # belum ada hasil
            print("Belum ada hasil. Jalankan menu 3 dulu.")  # pesan
            return  # kembali
        path = self.ask_str("Nama file PNG", "grafik_running_time.png")  # nama file
        if save_plot(self.last, path):  # buat grafik; True jika sukses
            print("Tersimpan di", path)  # konfirmasi

    def settings(self) -> None:  # menu 6: ubah batas rekursif
        print("\n== Pengaturan ==")  # judul
        print("Rekursif dilewati jika jumlah panggilan (2*C(n,k)-1) melebihi batas ini.")  # penjelasan
        v = self.ask_int("Batas panggilan rekursif", self.rec_limit)  # input batas baru
        if v < 1:  # tidak boleh nol/negatif
            print("Batas harus > 0.")  # pesan
            return  # kembali
        self.rec_limit = v  # simpan batas baru

    def run(self) -> None:  # loop utama aplikasi
        self.banner()  # tampilkan judul
        actions = {"1": self.single, "2": self.pascal, "3": self.benchmark,  # peta pilihan -> fungsi
                   "4": self.export, "5": self.save_png, "6": self.settings}  # lanjutan peta menu
        while not self.eof:  # ulangi sampai keluar / input habis
            self.menu()  # tampilkan menu
            choice = self.ask("Pilih menu: ")  # baca pilihan
            if choice == "0":  # keluar
                print("Sampai jumpa!")  # salam
                return  # akhiri loop
            if choice in actions:  # pilihan valid
                actions[choice]()  # panggil fungsi menu yang sesuai
            elif choice:  # tidak kosong tapi tidak dikenal
                print("Menu tidak dikenal.")  # pesan
