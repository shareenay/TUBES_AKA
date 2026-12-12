"""Algoritma ITERATIF: tabulasi bottom-up identitas Pascal (satu baris, 1D).

C(n,k) = C(n-1,k-1) + C(n-1,k)
Waktu: Θ(n·k') dengan k' = min(k, n-k)  ->  Θ(n²) untuk k = n/2.  Ruang: O(k').
"""


def iterative(n: int, k: int) -> int:
    if k < 0 or k > n:
        return 0
    k = min(k, n - k)  # simetri: C(n,k) = C(n,n-k)
    row = [0] * (k + 1)
    row[0] = 1
    for i in range(1, n + 1):
        for j in range(min(i, k), 0, -1):
            row[j] += row[j - 1]
    return row[k]
