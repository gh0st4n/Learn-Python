"""
02ErrorHandling.py — contoh kode untuk catatan src/01Data&Algorithm/Next/02ErrorHandling.md

Mencakup: jenis exception, try/except/else/finally, raise,
raise from, exception sendiri, EAFP vs LBYL, context manager,
retry, dan traceback.

Jalankan dengan:
    python3 "src/01Data&Algorithm/Next/02ErrorHandling.py"
"""

import traceback
from contextlib import contextmanager


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 46)
    print(teks)
    print("=" * 46)


# =========================================================
# 1. Exception bawaan yang sering muncul
# =========================================================
judul("1. Exception Bawaan")

kasus = [
    ("ValueError", lambda: int("abc")),
    ("ZeroDivisionError", lambda: 10 / 0),
    ("IndexError", lambda: [1, 2, 3][99]),
    ("KeyError", lambda: {"a": 1}["b"]),
    ("TypeError", lambda: "teks" + 5),
]

for nama, aksi in kasus:
    try:
        aksi()
    except Exception as e:
        print(f"{nama:18s} -> {type(e).__name__}: {e}")


# =========================================================
# 2. try / except / else / finally
# =========================================================
judul("2. try / except / else / finally")


def bagi(a, b):
    """Bagi a dengan b dengan alur lengkap."""
    try:
        hasil = a / b
    except ZeroDivisionError:
        print("  except: tidak bisa dibagi nol")
        return None
    else:
        print("  else: berhasil, hasil =", hasil)
        return hasil
    finally:
        print("  finally: selalu jalan (bersih-bersih)")


print("bagi(10, 2):")
bagi(10, 2)
print("bagi(10, 0):")
bagi(10, 0)


# =========================================================
# 3. raise dan raise from
# =========================================================
judul("3. raise dan raise from")


def akar_kuadrat(x):
    if x < 0:
        raise ValueError(f"tidak bisa akar dari bilangan negatif: {x}")
    return x ** 0.5


try:
    akar_kuadrat(-4)
except ValueError as e:
    print("tertangkap:", e)

# raise from: simpan error asli sebagai penyebab


def baca_umur(teks):
    try:
        return int(teks)
    except ValueError as e:
        raise ValueError(f"umur tidak valid: {teks!r}") from e


try:
    baca_umur("dua puluh")
except ValueError as e:
    print("pesan     :", e)
    print("penyebab  :", type(e.__cause__).__name__, "->", e.__cause__)

# raise ulang error yang sama


def cek_data(data):
    try:
        return data["nilai"]
    except KeyError:
        print("  mencatat error, lalu raise ulang")
        raise


try:
    cek_data({"nama": "Andi"})
except KeyError as e:
    print("sampai ke pemanggil:", repr(e))


# =========================================================
# 4. Exception sendiri
# =========================================================
judul("4. Exception Sendiri")


class GalatValidasi(Exception):
    """Error dasar untuk validasi data."""

    def __init__(self, pesan, field=None):
        super().__init__(pesan)
        self.pesan = pesan
        self.field = field

    def __str__(self):
        if self.field:
            return f"[{self.field}] {self.pesan}"
        return self.pesan


class NilaiTerlaluKecil(GalatValidasi):
    """Nilai di bawah batas minimum."""


def validasi_umur(umur):
    if not isinstance(umur, int):
        raise GalatValidasi("umur harus int", field="umur")
    if umur < 0:
        raise NilaiTerlaluKecil("umur tidak boleh negatif", field="umur")
    return umur


for input_umur in [20, "20", -5]:
    try:
        print("umur valid:", validasi_umur(input_umur))
    except NilaiTerlaluKecil as e:
        print("NilaiTerlaluKecil ->", e)
    except GalatValidasi as e:
        print("GalatValidasi     ->", e)
    except Exception as e:
        print("error lain:", e)


# =========================================================
# 5. EAFP vs LBYL
# =========================================================
judul("5. EAFP vs LBYL")

data = {"Andi": 80}

# LBYL: Look Before You Leap (cek dulu, baru pakai)
if "Budi" in data:
    print("LBYL:", data["Budi"])
else:
    print("LBYL: Budi tidak ada")

# EAFP: Easier to Ask Forgiveness than Permission (coba, tangani kalau gagal)
try:
    print("EAFP:", data["Budi"])
except KeyError:
    print("EAFP: Budi tidak ada")


# =========================================================
# 6. Context manager: with
# =========================================================
judul("6. Context Manager")


@contextmanager
def waktu_proses(nama):
    """Contoh context manager: cetak mulai dan selesai."""
    print(f"mulai  : {nama}")
    try:
        yield
    finally:
        print(f"selesai: {nama}")


with waktu_proses("hitung angka"):
    hasil = sum(range(1, 6))
    print("  hasil =", hasil)


# Context manager dengan class: __enter__ dan __exit__
class SumberDaya:
    def __enter__(self):
        print("  buka sumber daya")
        return self

    def __exit__(self, tipe, nilai, tb):
        print("  tutup sumber daya (selalu)")
        return False       # False = error tidak ditelan


try:
    with SumberDaya() as s:
        print("  pakai sumber daya")
        raise RuntimeError("contoh error di dalam with")
except RuntimeError as e:
    print("error setelah with:", e)


# =========================================================
# 7. Retry: ulang beberapa kali
# =========================================================
judul("7. Retry")

percobaan = {"ke": 0}


def operasi_tidak_stabil():
    """Gagal dua kali, berhasil di percobaan ketiga."""
    percobaan["ke"] += 1
    if percobaan["ke"] < 3:
        raise ConnectionError(f"gagal percobaan {percobaan['ke']}")
    return "berhasil"


def coba_ulang(fungsi, batas=3):
    for ke in range(1, batas + 1):
        try:
            return fungsi()
        except ConnectionError as e:
            print(f"  percobaan {ke} gagal: {e}")
    raise RuntimeError(f"gagal setelah {batas} percobaan")


print("hasil:", coba_ulang(operasi_tidak_stabil))


# =========================================================
# 8. Traceback dan logging
# =========================================================
judul("8. Traceback dan Logging")


def tingkat_3():
    raise ValueError("error dari tingkat terdalam")


def tingkat_2():
    tingkat_3()


def tingkat_1():
    tingkat_2()


try:
    tingkat_1()
except ValueError:
    baris = traceback.format_exc().strip().splitlines()
    print("ringkasan traceback:")
    for b in baris[-3:]:
        print(" ", b.strip())

# Logging: catat error tanpa menghentikan program
import logging

logging.basicConfig(level=logging.ERROR, format="%(levelname)s: %(message)s")
try:
    int("x")
except ValueError:
    logging.error("input bukan angka", exc_info=True)
