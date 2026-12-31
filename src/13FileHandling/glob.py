"""
glob.py — contoh kode untuk catatan src/13FileHandling/glob.md

Mencakup: glob.glob, iglob, pola * ? [], rekursif **, glob.escape,
perbandingan dengan pathlib, dan hasil kosong.

Catatan:
- File ini bernama glob.py, sama dengan modul bawaan `glob`.
  Saat dijalankan, folder skrip dihapus dari sys.path agar `import glob`
  memakai modul bawaan Python, bukan file ini.
- Semua file demo dibuat di folder sementara dan otomatis dihapus.

Jalankan:
    python3 "src/13FileHandling/glob.py"
"""

import os
import sys

# Folder ini berisi glob.py (file ini). Hapus dari sys.path sebelum
# mengimpor modul bawaan `glob`, supaya tidak mengimpor dirinya sendiri.
_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path = [p for p in sys.path if os.path.abspath(p or os.getcwd()) != _DIR]

import glob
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

        # Buat beberapa file dan folder untuk demo
        (base / "a.txt").write_text("A", encoding="utf-8")
        (base / "b.txt").write_text("B", encoding="utf-8")
        (base / "c.py").write_text("print('c')", encoding="utf-8")
        (base / "catatan1.txt").write_text("1", encoding="utf-8")
        (base / "catatan2.txt").write_text("2", encoding="utf-8")
        (base / "note.md").write_text("md", encoding="utf-8")
        (base / "[1].txt").write_text("kurung", encoding="utf-8")
        (base / "sub").mkdir()
        (base / "sub" / "d.txt").write_text("D", encoding="utf-8")
        (base / "sub" / "script.py").write_text("print('sub')", encoding="utf-8")
        (base / "sub" / "dalam").mkdir()
        (base / "sub" / "dalam" / "e.py").write_text("print('e')", encoding="utf-8")

        # -----------------------------------------------------
        # 0. Info modul glob
        # -----------------------------------------------------
        judul("0. Info Modul glob")
        print("modul glob :", glob.__file__)
        print("glob mencari file/folder berdasarkan pola nama (wildcard).")
        print("Pola: * (apa saja), ? (satu karakter), [abc] (pilihan), ** (rekursif).")

        # -----------------------------------------------------
        # 1. Pola dasar bintang *
        # -----------------------------------------------------
        judul("1. Pola *")
        hasil = glob.glob("*.txt", root_dir=base)
        print("*.txt      :", sorted(hasil))
        print("Pola '*.txt' hanya mencari di folder base (tanpa masuk subfolder).")

        # -----------------------------------------------------
        # 2. Tanda tanya dan kurung siku
        # -----------------------------------------------------
        judul("2. Pola ? dan []")
        print("catatan?.txt :", sorted(glob.glob("catatan?.txt", root_dir=base)))
        print("[ab].txt     :", sorted(glob.glob("[ab].txt", root_dir=base)))
        print("[a-c].*.     :", sorted(glob.glob("[a-c].*", root_dir=base)))
        print("? = tepat satu karakter, [] = pilihan satu karakter.")

        # -----------------------------------------------------
        # 3. Rekursif dengan **
        # -----------------------------------------------------
        judul("3. Rekursif **")
        print("*.py (biasa)       :", sorted(glob.glob("*.py", root_dir=base)))
        print("**/*.py (rekursif) :", sorted(glob.glob("**/*.py", root_dir=base, recursive=True)))
        print("**/*.txt (rekursif):", sorted(glob.glob("**/*.txt", root_dir=base, recursive=True)))
        print("Tanpa recursive=True, '**' hanya dianggap satu bintang biasa.")
        print("File di folder tersembunyi (diawali titik) tidak ikut kecuali include_hidden=True.")

        # -----------------------------------------------------
        # 4. iglob: iterator hemat memori
        # -----------------------------------------------------
        judul("4. iglob")
        it = glob.iglob("**/*.py", root_dir=base, recursive=True)
        print("tipe iglob :", type(it).__name__)
        print("hasil      :", sorted(it))
        print("iglob mengembalikan iterator, tidak menyimpan semua hasil di memori.")

        # -----------------------------------------------------
        # 5. glob.escape untuk karakter khusus
        # -----------------------------------------------------
        judul("5. glob.escape")
        print("tanpa escape '[1].txt' :", sorted(glob.glob("[1].txt", root_dir=base)))
        pola = glob.escape("[1].txt")
        print("pola escape           :", pola)
        print("dengan escape         :", sorted(glob.glob(pola, root_dir=base)))
        print("glob.escape melindungi karakter * ? [ dari arti wildcard.")

        # -----------------------------------------------------
        # 6. Hasil kosong
        # -----------------------------------------------------
        judul("6. Hasil Kosong")
        print("*.docx :", sorted(glob.glob("*.docx", root_dir=base)))
        print("Jika tidak ada yang cocok, glob mengembalikan list kosong [].")

        # -----------------------------------------------------
        # 7. pathlib sebagai alternatif
        # -----------------------------------------------------
        judul("7. pathlib")
        print("Path.glob('*.txt')  :", sorted(p.name for p in base.glob("*.txt")))
        print("Path.rglob('*.py')  :", sorted(str(p.relative_to(base)) for p in base.rglob("*.py")))
        print("pathlib mengembalikan objek Path; glob mengembalikan string.")

        # -----------------------------------------------------
        # 8. Ringkasan
        # -----------------------------------------------------
        judul("8. Ringkasan")
        print("glob.glob('*.txt')          -> semua .txt di folder ini")
        print("glob.glob('**/*.py', recursive=True) -> rekursif")
        print("glob.iglob(...)             -> iterator")
        print("glob.escape(nama)           -> aman untuk nama berisi * ? [")
        print("Path.glob / Path.rglob      -> alternatif pathlib")
        print("Tidak ada yang cocok        -> list kosong []")


if __name__ == "__main__":
    main()
