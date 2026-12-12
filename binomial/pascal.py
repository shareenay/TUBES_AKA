"""Visualisasi segitiga Pascal di terminal."""

MAX_ROWS = 15  # agar muat di lebar terminal (~100 kolom)


def print_pascal(n: int, hk: int, color: bool = True) -> None:
    """Cetak segitiga Pascal baris 0..n, sel C(n,hk) disorot dengan [..]."""
    rows = []
    for i in range(n + 1):
        row = [1] * (i + 1)
        for j in range(1, i):
            row[j] = rows[i - 1][j - 1] + rows[i - 1][j]
        rows.append(row)

    w = len(str(rows[n][n // 2])) + 2
    if w % 2:
        w += 1
    print(f"\nSegitiga Pascal (baris 0..{n}), sel [..] = C({n},{hk})\n")
    for i, row in enumerate(rows):
        out = [f"n={i:2d} ", " " * ((n - i) * w // 2)]
        for j, v in enumerate(row):
            s = str(v)
            hl = i == n and j == hk
            if hl:
                s = f"[{s}]"
            left = max((w - len(s)) // 2, 0)
            right = max(w - len(s) - left, 0)
            text = f"\x1b[1;30;42m{s}\x1b[0m" if hl and color else s
            out.append(" " * left + text + " " * right)
        print("".join(out))
