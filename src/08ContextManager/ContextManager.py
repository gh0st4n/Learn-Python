"""
ContextManager.py — contoh kode untuk catatan src/08ContextManager/ContextManager.md

Mencakup: with pada file, context manager berbasis class
(__enter__/__exit__), penanganan error di __exit__, decorator
@contextmanager, suppress/closing, ExitStack, dan mengukur waktu.

Jalankan dengan:
    python3 "src/08ContextManager/ContextManager.py"
"""

import time
from contextlib import ExitStack, closing, contextmanager, suppress
from pathlib import Path
from tempfile import TemporaryDirectory


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 50)
    print(teks)
    print("=" * 50)


# =========================================================
# 1. with pada file: menutup otomatis
# =========================================================
judul("1. with pada File")

with TemporaryDirectory() as folder:
    berkas = Path(folder) / "catatan.txt"

    with open(berkas, "w", encoding="utf-8") as f:
        f.write("baris pertama\n")
        f.write("baris kedua\n")
    print("file tertutup setelah with:", f.closed)     # True

    with open(berkas, encoding="utf-8") as f:
        print("isi file:")
        for nomor, baris in enumerate(f, 1):
            print(f"  {nomor}: {baris.strip()}")


# =========================================================
# 2. Context manager berbasis class
# =========================================================
judul("2. Context Manager Berbasis Class")

class SumberDaya:
    """Contoh resource: buka saat masuk, tutup saat keluar."""

    def __init__(self, nama):
        self.nama = nama
        self.terbuka = False

    def __enter__(self):
        print(f"  buka  : {self.nama}")
        self.terbuka = True
        return self                    # nilai yang diterima `as ...`

    def __exit__(self, tipe_error, error, traceback):
        print(f"  tutup : {self.nama}")
        self.terbuka = False
        return False                   # False = error tidak ditelan


with SumberDaya("database") as db:
    print("  pakai :", db.nama, "| terbuka:", db.terbuka)

print("setelah with | terbuka:", db.terbuka)


# =========================================================
# 3. Error di dalam with: __exit__ tetap jalan
# =========================================================
judul("3. Error di Dalam with")

try:
    with SumberDaya("koneksi"):
        raise ValueError("gagal di tengah proses")
except ValueError as e:
    print("error diteruskan:", e)

# __exit__ mengembalikan True -> error ditelan
class Penelan:
    def __enter__(self):
        return self

    def __exit__(self, tipe, nilai, tb):
        print("  error ditelan:", tipe.__name__ if tipe else None)
        return True

with Penelan():
    raise RuntimeError("ini tidak akan terlihat")

print("program lanjut setelah error ditelan")


# =========================================================
# 4. @contextmanager: versi singkat tanpa class
# =========================================================
judul("4. @contextmanager")

@contextmanager
def waktu_proses(nama):
    """Cetak mulai/selesai dan ukur waktu. Bagian sebelum yield = setup."""
    mulai = time.perf_counter()
    print(f"  mulai  : {nama}")
    try:
        yield                          # blok with berjalan di sini
    finally:
        lama = (time.perf_counter() - mulai) * 1000
        print(f"  selesai: {nama} ({lama:.4f} ms)")


with waktu_proses("jumlahkan angka"):
    total = sum(range(1000))
print("hasil total:", total)

# @contextmanager juga menangani error jika ada try/finally
try:
    with waktu_proses("proses gagal"):
        raise ValueError("contoh")
except ValueError as e:
    print("error:", e)


# =========================================================
# 5. suppress dan closing bawaan contextlib
# =========================================================
judul("5. suppress dan closing")

# suppress: abaikan error jenis tertentu
with suppress(FileNotFoundError):
    open("file-yang-tidak-ada.txt")
print("FileNotFoundError diabaikan, program lanjut")

with suppress(ZeroDivisionError):
    hasil = 10 / 0
print("ZeroDivisionError diabaikan")


# closing: panggil .close() otomatis
class Koneksi:
    def close(self):
        print("  koneksi ditutup")

with closing(Koneksi()):
    print("  pakai koneksi")


# =========================================================
# 6. ExitStack: banyak resource sekaligus
# =========================================================
judul("6. ExitStack")

with ExitStack() as stack:
    nama_sumber = [stack.enter_context(SumberDaya(f"resource-{i}")) for i in range(2)]
    print("  pakai :", [s.nama for s in nama_sumber])
# Semua resource ditutup otomatis (urutan terbalik)


# =========================================================
# 7. Reusable context manager
# =========================================================
judul("7. Bisa Dipakai Berulang?")

class Blok:
    def __enter__(self):
        print("  masuk")
        return self

    def __exit__(self, *args):
        print("  keluar")

blok = Blok()
with blok:
    print("  pertama")
with blok:
    print("  kedua")     # class seperti ini aman dipakai berulang
