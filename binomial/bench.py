"""Pengukuran running time iteratif vs rekursif."""
import csv
import time
from dataclasses import dataclass

from .iterative import iterative
from .recursive import recursive

NOT_RUN = -1.0   # algoritma tidak dipilih user
SKIPPED = -2.0   # dilewati: estimasi pemanggilan melebihi batas


@dataclass
class Result:
    n: int
    k: int
    value: int
    iter_ns: float = NOT_RUN
    rec_ns: float = NOT_RUN
    calls: int = 0  # jumlah pemanggilan rekursif = 2*C(n,k) - 1


# Variasi k agar analisis mencakup kasus terburuk dan terbaik.
SCENARIOS = [
    ("k = n/2 (memilih setengah dari total orang)", lambda n: n // 2),
    ("k = n/4 (memilih seperempat dari total orang)", lambda n: n // 4),
    ("k = 3 (memilih tepat 3 orang)", lambda n: min(n, 3)),
]


def make_sizes(start: int, end: int, step: int):
    return list(range(start, end + 1, max(step, 1)))


def measure(f) -> float:
    """Ulangi f hingga total >= 5 ms, kembalikan rata-rata ns per eksekusi."""
    for _ in range(3):  # pemanasan agar pengukuran pertama tidak "dingin"
        f()
    reps = 1
    while True:
        t0 = time.perf_counter_ns()
        for _ in range(reps):
            f()
        el = time.perf_counter_ns() - t0
        if el >= 5_000_000 or reps >= 1 << 20:
            return el / reps
        reps *= 2


def run(sizes, k_func, do_iter: bool, do_rec: bool, rec_limit: int):
    results = []
    for n in sizes:
        k = max(0, min(k_func(n), n))
        c = iterative(n, k)  # di luar pengukuran waktu
        r = Result(n, k, c)
        if do_iter:
            r.iter_ns = measure(lambda: iterative(n, k))
        if do_rec:
            if 2 * c - 1 <= rec_limit:
                r.calls = 2 * c - 1
                r.rec_ns = measure(lambda: recursive(n, k))
            else:
                r.rec_ns = SKIPPED
        results.append(r)
    return results


def write_csv(path: str, results) -> None:
    def num(v):
        return "" if v < 0 else f"{v:.2f}"

    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["n", "k", "value", "iter_ns", "rec_ns", "rec_calls"])
        for r in results:
            calls = r.calls if r.rec_ns >= 0 else ""
            w.writerow([r.n, r.k, r.value, num(r.iter_ns), num(r.rec_ns), calls])
