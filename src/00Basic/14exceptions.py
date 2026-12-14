"""
14exceptions.py — contoh kode untuk catatan src/00Basic/14exceptions.md

Mencakup: try/except, except spesifik, beberapa except, else, finally,
raise, exception sendiri, hierarki exception, pesan error, dan assert.

Jalankan dengan:
    python3 src/00Basic/14exceptions.py
"""


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 46)
    print(teks)
    print("=" * 46)


# =========================================================
# 1. Error Tanpa Penanganan
# =========================================================
judul("1. Error Tanpa Penanganan")

# Kode ini akan menghentikan program, jadi dibungkus try/except
# hanya untuk memperlihatkan jenis errornya.
try:
    angka = int("abc")
except ValueError as e:
    print("int('abc')   -> ValueError:", e)

print("program tetap jalan setelah error ditangani")


# =========================================================
# 2. try / except
# =========================================================
judul("2. try / except")


def bagi(a, b):
    try:
        hasil = a / b
        print(f"{a} / {b} = {hasil}")
    except ZeroDivisionError:
        print(f"{a} / {b} -> tidak bisa dibagi nol")


bagi(10, 2)
bagi(10, 0)


# =========================================================
# 3. Menangkap Pesan Error
# =========================================================
judul("3. Menangkap Pesan Error")

try:
    int("12x")
except ValueError as e:
    print("tipe error   :", type(e).__name__)
    print("pesan error  :", e)


# =========================================================
# 4. Beberapa except
# =========================================================
judul("4. Beberapa except")


def parse_data(teks, indeks):
    try:
        data = teks.split(",")
        return int(data[indeks])
    except ValueError:
        print("  data bukan angka")
    except IndexError:
        print("  indeks di luar jangkauan")
    except Exception as e:
        print("  error lain:", type(e).__name__)


print("parse_data('1,2,3', 1) :", parse_data("1,2,3", 1))
print("parse_data('1,2,3', 9) :", parse_data("1,2,3", 9))
print("parse_data('1,x,3', 1) :", parse_data("1,x,3", 1))


# =========================================================
# 5. Satu except untuk Beberapa Error
# =========================================================
judul("5. Satu except untuk Beberapa Error")

for nilai in ["10", "abc", None]:
    try:
        print(f"  int({nilai!r}) =", int(nilai))
    except (ValueError, TypeError) as e:
        print(f"  int({nilai!r}) -> {type(e).__name__}: {e}")


# =========================================================
# 6. else
# =========================================================
judul("6. else")

for teks in ["42", "abc"]:
    try:
        angka = int(teks)
    except ValueError:
        print(f"  {teks!r} gagal dikonversi")
    else:
        print(f"  {teks!r} berhasil -> {angka} (blok else)")


# =========================================================
# 7. finally
# =========================================================
judul("7. finally")


def buka_file(nama):
    try:
        print(f"  membuka {nama}")
        raise FileNotFoundError(f"{nama} tidak ada")
    except FileNotFoundError as e:
        print("  error:", e)
    finally:
        print("  finally: sumber daya ditutup")


buka_file("data.txt")

# finally tetap jalan walau ada return
def uji_finally():
    try:
        return "dari try"
    finally:
        print("  finally jalan sebelum return")


print("  hasil        :", uji_finally())


# =========================================================
# 8. raise
# =========================================================
judul("8. raise")


def cek_umur(umur):
    if umur < 0:
        raise ValueError("umur tidak boleh negatif")
    if umur < 17:
        raise ValueError(f"umur {umur} belum cukup")
    return "boleh masuk"


print("cek_umur(20) :", cek_umur(20))

for umur in [-5, 10]:
    try:
        cek_umur(umur)
    except ValueError as e:
        print(f"cek_umur({umur}) -> ValueError: {e}")

# raise tanpa argumen meneruskan error yang sedang ditangani
try:
    try:
        int("abc")
    except ValueError:
        print("  error pertama ditangkap, lalu diteruskan")
        raise
except ValueError as e:
    print("  ditangkap lagi:", e)


# =========================================================
# 9. Exception Sendiri
# =========================================================
judul("9. Exception Sendiri")


class SaldoTidakCukupError(Exception):
    """Error khusus saat saldo tidak cukup."""

    def __init__(self, saldo, jumlah):
        self.saldo = saldo
        self.jumlah = jumlah
        super().__init__(f"saldo {saldo} kurang dari {jumlah}")


def tarik_saldo(saldo, jumlah):
    if jumlah > saldo:
        raise SaldoTidakCukupError(saldo, jumlah)
    return saldo - jumlah


print("tarik_saldo(50000, 20000) :", tarik_saldo(50000, 20000))

try:
    tarik_saldo(10000, 25000)
except SaldoTidakCukupError as e:
    print("error      :", e)
    print("saldo      :", e.saldo)
    print("jumlah     :", e.jumlah)
    print("tipe       :", type(e).__name__)


# =========================================================
# 10. Hierarki Exception
# =========================================================
judul("10. Hierarki Exception")

print("ZeroDivisionError -> ArithmeticError :", issubclass(ZeroDivisionError, ArithmeticError))
print("ArithmeticError   -> Exception       :", issubclass(ArithmeticError, Exception))
print("Exception         -> BaseException   :", issubclass(Exception, BaseException))

# menangkap induk ikut menangkap anak
try:
    hasil = 1 / 0
except ArithmeticError as e:
    print("ditangkap ArithmeticError:", type(e).__name__, "-", e)


# =========================================================
# 11. Exception Umum
# =========================================================
judul("11. Exception Umum")

contoh = [
    ("ValueError", lambda: int("abc")),
    ("TypeError", lambda: "2" + 2),
    ("ZeroDivisionError", lambda: 1 / 0),
    ("IndexError", lambda: [1, 2, 3][9]),
    ("KeyError", lambda: {"a": 1}["b"]),
    ("NameError", lambda: variabel_asing),
    ("AttributeError", lambda: "teks".tidak_ada()),
]

for nama, aksi in contoh:
    try:
        aksi()
    except Exception as e:
        print(f"  {nama:18} -> {type(e).__name__}: {e}")


# =========================================================
# 12. Contoh Nyata: Konversi Aman
# =========================================================
judul("12. Konversi Aman")


def ke_angka(teks, default=0):
    """Kembalikan int, atau default bila gagal."""
    try:
        return int(teks)
    except (ValueError, TypeError):
        return default


data = ["10", "abc", "25", None]
hasil = [ke_angka(x, -1) for x in data]
print("input        :", data)
print("hasil        :", hasil)
print("jumlah       :", sum(hasil))


# =========================================================
# 13. assert
# =========================================================
judul("13. assert")


def luas(sisi):
    assert sisi > 0, "sisi harus lebih dari 0"
    return sisi * sisi


print("luas(4)      :", luas(4))

try:
    luas(-2)
except AssertionError as e:
    print("luas(-2)     -> AssertionError:", e)


# =========================================================
# 14. Pola yang Benar
# =========================================================
judul("14. Pola yang Benar")

# hindari except kosong: error asli hilang tanpa jejak
try:
    hasil = int("abc")
except ValueError as e:
    print("catat error   :", e)
else:
    print("hasil         :", hasil)
finally:
    print("selesai, program lanjut")
