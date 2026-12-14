"""Tugas Besar Analisis Kompleksitas Algoritma 2026/2027.

Koefisien Binomial C(n,k): perbandingan algoritma iteratif vs rekursif.
Jalankan:  python main.py   (tambahkan --nocolor jika warna ANSI tidak tampil)
"""
import argparse
import os
import sys

from binomial.menu import App


def main() -> None:
    parser = argparse.ArgumentParser(description="C(n,k): iteratif vs rekursif")
    parser.add_argument("--nocolor", action="store_true", help="matikan warna ANSI")
    args = parser.parse_args()
    try:  # agar karakter █ ▒ µ tampil di terminal Windows
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass
    os.system("")  # mengaktifkan ANSI di Windows 10+, tidak berbahaya di OS lain
    App(color=not args.nocolor).run()


if __name__ == "__main__":
    main()
