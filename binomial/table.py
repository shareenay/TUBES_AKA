from .bench import SKIPPED  # penanda "dilewati" dari modul bench
from .format import format_ns, short_val  # pemformat waktu dan bilangan panjang


def print_table(results) -> None:  # cetak tabel perbandingan
    """Tabel perbandingan running time iteratif vs rekursif."""
    print(f"{'n':>5} {'k':>5}  {'C(n,k)':<24} {'Iteratif':>13} {'Rekursif':>13} "  # baris judul kolom (rata kanan/kiri)
          f"{'Rasio R/I':>10} {'Panggilan rek.':>16}")  # lanjutan judul: rasio dan jumlah panggilan
    print("-" * 93)  # garis pemisah
    any_skip = False  # apakah ada baris rekursif yang dilewati
    for r in results:  # satu baris tabel per hasil
        it = format_ns(r.iter_ns) if r.iter_ns >= 0 else "-"  # waktu iteratif, "-" jika tidak dijalankan
        rc, calls = "-", "-"  # default rekursif: tidak ada
        if r.rec_ns >= 0:  # rekursif berhasil diukur
            rc, calls = format_ns(r.rec_ns), str(r.calls)  # tampilkan waktu dan jumlah panggilan
        elif r.rec_ns == SKIPPED:  # rekursif sengaja dilewati
            rc, any_skip = "dilewati", True  # tandai di tabel dan catat untuk catatan kaki
        ratio = f"{r.rec_ns / r.iter_ns:.1f}x" if r.iter_ns > 0 and r.rec_ns >= 0 else "-"  # rasio rekursif/iteratif
        print(f"{r.n:>5} {r.k:>5}  {short_val(r.value):<24} {it:>13} {rc:>13} "  # cetak satu baris data
              f"{ratio:>10} {calls:>16}")  # lanjutan kolom rasio dan panggilan
    if any_skip:  # beri catatan kaki bila ada yang dilewati
        print("dilewati: estimasi jumlah panggilan rekursif melebihi batas (menu 6)")  # penjelasan singkat
