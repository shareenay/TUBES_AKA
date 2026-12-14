def format_ns(ns: float) -> str:  # ubah nanodetik ke satuan yang enak dibaca
    """Nanodetik -> teks yang mudah dibaca."""
    if ns < 1e3:  # kurang dari 1000 ns
        return f"{ns:.1f} ns"  # tampilkan dalam nanodetik
    if ns < 1e6:  # kurang dari 1 juta ns
        return f"{ns / 1e3:.2f} µs"  # mikrodetik
    if ns < 1e9:  # kurang dari 1 miliar ns
        return f"{ns / 1e6:.2f} ms"  # milidetik
    return f"{ns / 1e9:.2f} s"  # sisanya dalam detik


def short_val(v: int) -> str:  # perpendek bilangan sangat panjang agar tabel rapi
    s = str(v)  # ubah bilangan menjadi teks
    return s if len(s) <= 22 else f"{s[:6]}...({len(s)} digit)"  # jika > 22 karakter: 6 digit awal + jumlah digit
