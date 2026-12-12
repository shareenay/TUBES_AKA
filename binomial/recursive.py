"""Algoritma REKURSIF: identitas Pascal langsung, tanpa memoization.

Jumlah pemanggilan T(n,k) = 2·C(n,k) - 1
  -> k = n/2 : Θ(2^n/√n) (eksponensial);  k tetap : Θ(n^k) (polinomial).
Ruang (stack): O(n).
"""
import sys

sys.setrecursionlimit(20000)  # kedalaman rekursi sampai n


def recursive(n: int, k: int) -> int:
    if k < 0 or k > n:
        return 0
    if k == 0 or k == n:
        return 1
    return recursive(n - 1, k - 1) + recursive(n - 1, k)


def recursive_count(n: int, k: int):
    """Sama seperti recursive(), tetapi mengembalikan (nilai, jumlah_pemanggilan)."""
    calls = 0

    def go(a: int, b: int) -> int:
        nonlocal calls
        calls += 1
        if b < 0 or b > a:
            return 0
        if b == 0 or b == a:
            return 1
        return go(a - 1, b - 1) + go(a - 1, b)

    value = go(n, k)
    return value, calls
