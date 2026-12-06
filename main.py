#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI — make.fun entry.

Writes one original Indonesian short story to /output/entry.txt.
Pure Python standard library, fully deterministic.
"""

import os

STORY = (
    "Setiap sore, Nara melipat perahu kertas dan melepaskannya ke laut. "
    "Di setiap perahu ia menulis satu kalimat untuk ayahnya yang tak pernah "
    "pulang dari melaut: hari ini ibu tersenyum, adikku sudah bisa berenang, "
    "aku juara lomba lari.\n"
    "\n"
    "Perahu-perahu itu tak pernah kembali\u2014sampai suatu sore, sebuah perahu "
    "kertas basah tersangkut di jaring ayahnya yang tergantung di beranda. "
    "Di dalamnya, tulisan tangan yang asing: 'Ayahmu membaca semua suratmu. "
    "Laut mengembalikannya karena ayahmu kini menjaga mercusuar di ujung sana.'\n"
    "\n"
    "Nara menatap mercusuar di kejauhan. Lampunya berkedip sekali, dua "
    "kali\u2014seperti seseorang yang melambaikan tangan.\n"
    "\n"
    "Sejak hari itu, setiap sore ia melipat dua perahu: satu untuk ayah, "
    "satu untuk penjaga mercusuar yang tak pernah ia kenal."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(STORY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
