"""
FileHandling.py — contoh kode untuk catatan src/13FileHandling/FileHandling.md

Mencakup: open/with, mode file, membaca (read/readline/readlines/iterasi),
menulis dan append, encoding, JSON, CSV, pathlib, file biner, dan error.

Semua file demo dibuat di folder sementara dan otomatis dihapus.

Jalankan:
    python3 "src/13FileHandling/FileHandling.py"
"""

import csv
import json
import os
import sys

# Folder ini berisi file bernama glob.py (materi). Saat skrip dijalankan dari
# folder yang sama, file itu menutupi modul bawaan `glob` yang dipakai pathlib.
# Hapus folder skrip dari sys.path agar `import glob` memakai modul Python.
_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path = [p for p in sys.path if os.path.abspath(p or os.getcwd()) != _DIR]

from pathlib import Path
from tempfile import TemporaryDirectory


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 50)
    print(teks)
    print("=" * 50)


def main():
    with TemporaryDirectory() as folder:
        base = Path(folder)

        # -----------------------------------------------------
        # 0. Info path
        # -----------------------------------------------------
        judul("0. File dan Path")
        print("Folder kerja sementara siap dipakai.")
        print("Gunakan pathlib.Path untuk mengelola path secara modern.")
        print("File demo tidak mengotori folder proyek.")

        # -----------------------------------------------------
        # 1. Menulis dan membaca file teks
        # -----------------------------------------------------
        judul("1. Tulis dan Baca Teks")
        catatan = base / "catatan.txt"
        with open(catatan, "w", encoding="utf-8") as f:
            f.write("Baris pertama\n")
            f.write("Baris kedua\n")

        with open(catatan, "r", encoding="utf-8") as f:
            isi = f.read()
        print("isi file:")
        print(isi, end="")
        print("jumlah karakter:", len(isi))
        print("with menutup file otomatis walau terjadi error.")

        # -----------------------------------------------------
        # 2. Mode file
        # -----------------------------------------------------
        judul("2. Mode File")
        mode_demo = base / "mode.txt"

        with open(mode_demo, "w", encoding="utf-8") as f:
            f.write("awal\n")
        with open(mode_demo, "a", encoding="utf-8") as f:
            f.write("tambahan\n")
        with open(mode_demo, "r", encoding="utf-8") as f:
            print("setelah 'w' lalu 'a':", repr(f.read()))

        try:
            with open(mode_demo, "x", encoding="utf-8") as f:
                f.write("tidak akan jalan")
        except FileExistsError:
            print("mode 'x' menolak menimpa file yang sudah ada -> FileExistsError")

        print("mode: r baca, w tulis ulang, a tambah, x buat baru, r+ baca+tulis")

        # -----------------------------------------------------
        # 3. Cara membaca file
        # -----------------------------------------------------
        judul("3. Cara Membaca File")
        contoh = base / "angka.txt"
        with open(contoh, "w", encoding="utf-8") as f:
            f.write("satu\ndua\ntiga\n")

        with open(contoh, "r", encoding="utf-8") as f:
            print("readline()  :", repr(f.readline()))

        with open(contoh, "r", encoding="utf-8") as f:
            print("readlines() :", [baris.strip() for baris in f.readlines()])

        with open(contoh, "r", encoding="utf-8") as f:
            print("iterasi     :", [baris.strip() for baris in f])

        print("Untuk file besar, iterasi baris lebih hemat memori dari read().")

        # -----------------------------------------------------
        # 4. Encoding
        # -----------------------------------------------------
        judul("4. Encoding")
        unicode_file = base / "unicode.txt"
        teks = "Halo, café — 日本語"
        with open(unicode_file, "w", encoding="utf-8") as f:
            f.write(teks)
        with open(unicode_file, "r", encoding="utf-8") as f:
            print("teks     :", f.read())
        print("ukuran   :", unicode_file.stat().st_size, "byte")
        print("Selalu sebut encoding='utf-8' agar hasil sama di semua OS.")

        # -----------------------------------------------------
        # 5. JSON
        # -----------------------------------------------------
        judul("5. JSON")
        data = {"nama": "Andi", "usia": 25, "hobi": ["baca", "koding"]}
        file_json = base / "data.json"

        with open(file_json, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

        with open(file_json, "r", encoding="utf-8") as f:
            kembali = json.load(f)
        print("dict asli   :", data)
        print("dict kembali:", kembali)
        print("sama?       :", data == kembali)

        teks_json = json.dumps(data)
        print("json.dumps  :", teks_json)
        print("json.loads  :", json.loads(teks_json) == data)

        # -----------------------------------------------------
        # 6. CSV
        # -----------------------------------------------------
        judul("6. CSV")
        file_csv = base / "siswa.csv"
        baris = [
            ["nama", "nilai"],
            ["Andi", 90],
            ["Budi", 85],
        ]
        with open(file_csv, "w", encoding="utf-8", newline="") as f:
            penulis = csv.writer(f)
            penulis.writerows(baris)

        with open(file_csv, "r", encoding="utf-8", newline="") as f:
            pembaca = csv.DictReader(f)
            hasil = list(pembaca)
        print("DictReader :", hasil)
        print("nilai Budi :", hasil[1]["nilai"])
        print("Pakai newline='' saat membuka CSV agar baris tidak ganda.")

        # -----------------------------------------------------
        # 7. pathlib
        # -----------------------------------------------------
        judul("7. pathlib")
        folder_baru = base / "sub"
        folder_baru.mkdir(exist_ok=True)
        g = folder_baru / "contoh.txt"
        g.write_text("isi dari pathlib", encoding="utf-8")
        print("nama file  :", g.name)
        print("induk      :", g.parent.name)
        print("suffix     :", g.suffix)
        print("ada?       :", g.exists())
        print("isi        :", g.read_text(encoding="utf-8"))

        g.rename(folder_baru / "baru.txt")
        print("setelah rename ada?", (folder_baru / "baru.txt").exists())
        for p in sorted(base.rglob("*.txt")):
            print("  ditemukan:", p.relative_to(base))

        # -----------------------------------------------------
        # 8. File biner
        # -----------------------------------------------------
        judul("8. File Biner")
        file_bin = base / "data.bin"
        with open(file_bin, "wb") as f:
            f.write(bytes([0, 1, 2, 255]))
        with open(file_bin, "rb") as f:
            data_bin = f.read()
        print("bytes      :", data_bin)
        print("panjang    :", len(data_bin), "byte")
        print("Mode 'b' dipakai untuk gambar, audio, atau data mentah.")

        # -----------------------------------------------------
        # 9. Menangani Error
        # -----------------------------------------------------
        judul("9. Menangani Error")
        try:
            with open(base / "tidak_ada.txt", "r", encoding="utf-8") as f:
                f.read()
        except FileNotFoundError:
            print("FileNotFoundError: file tidak ada, tangani dengan try/except")

        try:
            with open(folder_baru, "r", encoding="utf-8") as f:
                f.read()
        except IsADirectoryError:
            print("IsADirectoryError: path adalah folder, bukan file")

        # -----------------------------------------------------
        # 10. Ringkasan
        # -----------------------------------------------------
        judul("10. Ringkasan")
        print("open + with       -> buka dan tutup file otomatis")
        print("mode r/w/a/x      -> baca, tulis, tambah, buat baru")
        print("encoding='utf-8'  -> aman lintas sistem")
        print("json / csv        -> format terstruktur")
        print("pathlib           -> path, cek ada, glob, rename")
        print("mode 'b'          -> file biner")
        print("try/except        -> tangani FileNotFoundError, dll.")


if __name__ == "__main__":
    main()
