"""Visualisasi grafik running time: ASCII di terminal + PNG (opsional)."""
import math

from .bench import SKIPPED
from .format import format_ns

WIDTH = 50


def print_chart(results, do_iter: bool, do_rec: bool) -> None:
    """Grafik batang horizontal, skala logaritmik (selisih bisa jutaan kali)."""
    max_ns = max([10.0] + [r.iter_ns for r in results] + [r.rec_ns for r in results])
    scale = math.log10(max_ns)

    def bar(v: float, ch: str) -> str:
        v = max(v, 1.0)
        return ch * max(round(math.log10(v) / scale * WIDTH), 1)

    print("GRAFIK RUNNING TIME (skala logaritmik: panjang bar ~ log10(waktu dalam ns))")
    print(f"  █ = Iteratif    ▒ = Rekursif    (bar penuh = {format_ns(max_ns)})\n")
    for r in results:
        label = f"n={r.n:<5}"
        blank = " " * len(label)
        if do_iter and r.iter_ns >= 0:
            print(f"{label} I |{bar(r.iter_ns, '█')} {format_ns(r.iter_ns)}")
            label = blank
        if do_rec:
            if r.rec_ns >= 0:
                print(f"{label} R |{bar(r.rec_ns, '▒')} {format_ns(r.rec_ns)}")
            elif r.rec_ns == SKIPPED:
                print(f"{label} R | (dilewati: terlalu lama)")


def save_plot(results, path: str) -> bool:
    """Simpan grafik garis PNG (butuh matplotlib). True jika berhasil."""
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib belum terpasang: pip install matplotlib")
        return False
    it = [(r.n, r.iter_ns) for r in results if r.iter_ns >= 0]
    rc = [(r.n, r.rec_ns) for r in results if r.rec_ns >= 0]
    plt.figure(figsize=(8, 5))
    if it:
        plt.plot(*zip(*it), "o-", label="Iteratif")
    if rc:
        plt.plot(*zip(*rc), "s-", label="Rekursif")
    plt.yscale("log")
    plt.xlabel("Ukuran input n")
    plt.ylabel("Running time (ns, skala log)")
    plt.title("Running time C(n,k): iteratif vs rekursif")
    plt.grid(True, which="both", alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(path, dpi=150)
    plt.close()
    return True
