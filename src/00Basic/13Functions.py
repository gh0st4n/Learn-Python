"""
13Functions.py — contoh kode untuk catatan src/00Basic/13Functions.md

Mencakup: definisi fungsi, parameter dan argumen, return,
default parameter, keyword argument, *args, **kwargs, scope,
docstring, lambda, type hint, dan jebakan default mutable.

Jalankan dengan:
    python3 src/00Basic/13Functions.py
"""


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 46)
    print(teks)
    print("=" * 46)


# =========================================================
# 1. Fungsi Pertama
# =========================================================
judul("1. Fungsi Pertama")


def sapa():
    """Fungsi tanpa parameter dan tanpa return."""
    print("Halo dari dalam fungsi!")


sapa()
sapa()

# fungsi adalah objek, bisa disimpan di variabel
lain = sapa
lain()


# =========================================================
# 2. Parameter dan Argumen
# =========================================================
judul("2. Parameter dan Argumen")


def sapa_nama(nama):
    """Parameter `nama` diisi saat fungsi dipanggil."""
    print("Halo,", nama)


sapa_nama("Andi")
sapa_nama("Budi")

try:
    sapa_nama()
except TypeError as e:
    print("tanpa argumen -> TypeError:", e)


# =========================================================
# 3. Return
# =========================================================
judul("3. Return")


def tambah(a, b):
    """Kembalikan hasil penjumlahan."""
    return a + b


hasil = tambah(3, 4)
print("tambah(3, 4)      :", hasil)
print("tambah(10, -5)    :", tambah(10, -5))

# tanpa return -> None
def tanpa_return(a):
    a * 2


print("tanpa return      :", tanpa_return(5))

# return menghentikan fungsi
def cek_angka(n):
    if n < 0:
        return "negatif"
    if n == 0:
        return "nol"
    return "positif"


print("cek_angka(-2)     :", cek_angka(-2))
print("cek_angka(0)      :", cek_angka(0))
print("cek_angka(7)      :", cek_angka(7))


# =========================================================
# 4. Beberapa Nilai Balik
# =========================================================
judul("4. Beberapa Nilai Balik")


def bagi(a, b):
    """Kembalikan hasil bagi dan sisa."""
    return a // b, a % b


hasil = bagi(7, 2)
print("bagi(7, 2)        :", hasil, type(hasil).__name__)

bulat, sisa = bagi(7, 2)
print("bulat, sisa       :", bulat, sisa)


# =========================================================
# 5. Default Parameter
# =========================================================
judul("5. Default Parameter")


def pangkat(angka, eksponen=2):
    """Eksponen default 2, jadi pangkat(5) = 25."""
    return angka ** eksponen


print("pangkat(5)        :", pangkat(5))
print("pangkat(5, 3)     :", pangkat(5, 3))
print("pangkat(2, 10)    :", pangkat(2, 10))

# parameter dengan default harus di belakang
def perkenalan(nama, kota="Jakarta"):
    return f"{nama} dari {kota}"


print("perkenalan('Andi')          :", perkenalan("Andi"))
print("perkenalan('Budi', 'Bandung'):", perkenalan("Budi", "Bandung"))

# jebakan: default mutable
def salah(item, daftar=[]):
    daftar.append(item)
    return daftar


print("salah('a')        :", salah("a"))
print("salah('b')        :", salah("b"))     # ikut menyimpan 'a'


def benar(item, daftar=None):
    if daftar is None:
        daftar = []
    daftar.append(item)
    return daftar


print("benar('a')        :", benar("a"))
print("benar('b')        :", benar("b"))


# =========================================================
# 6. Keyword Argument
# =========================================================
judul("6. Keyword Argument")


def buat_profil(nama, umur, kota):
    return f"{nama}, {umur} tahun, {kota}"


print("posisional       :", buat_profil("Andi", 20, "Jakarta"))
print("keyword          :", buat_profil(kota="Bandung", umur=22, nama="Budi"))

try:
    buat_profil("Citra", 20)
except TypeError as e:
    print("kurang argumen   -> TypeError:", e)


# =========================================================
# 7. *args
# =========================================================
judul("7. *args")


def jumlahkan(*angka):
    """*angka menampung semua argumen posisional sebagai tuple."""
    print("tipe angka :", type(angka).__name__, "->", angka)
    return sum(angka)


print("jumlahkan(1, 2)      :", jumlahkan(1, 2))
print("jumlahkan(1, 2, 3, 4):", jumlahkan(1, 2, 3, 4))
print("jumlahkan()          :", jumlahkan())


# =========================================================
# 8. **kwargs
# =========================================================
judul("8. **kwargs")


def tampilkan_data(**data):
    """**data menampung keyword argument sebagai dict."""
    print("tipe data :", type(data).__name__)
    for key, value in data.items():
        print(f"  {key} = {value}")


tampilkan_data(nama="Andi", umur=20, kota="Jakarta")


# =========================================================
# 9. Urutan Parameter
# =========================================================
judul("9. Urutan Parameter")


def lengkap(a, b=2, *args, **kwargs):
    print("a      :", a)
    print("b      :", b)
    print("args   :", args)
    print("kwargs :", kwargs)


lengkap(1, 3, 5, 7, nama="Andi", umur=20)


# =========================================================
# 10. Scope (Local dan Global)
# =========================================================
judul("10. Scope")

global_var = "aku global"


def lihat_scope():
    local_var = "aku local"
    print("di dalam   :", local_var)
    print("di dalam   :", global_var)


lihat_scope()

try:
    print(local_var)
except NameError as e:
    print("di luar    -> NameError:", e)

# mengubah variabel global
angka = 10


def ubah_global():
    global angka
    angka = 99


ubah_global()
print("angka setelah ubah_global :", angka)


# =========================================================
# 11. Docstring
# =========================================================
judul("11. Docstring")


def luas_persegi(sisi):
    """Hitung luas persegi.

    Parameter:
        sisi (int | float): panjang sisi.

    Return:
        int | float: sisi * sisi.
    """
    return sisi * sisi


print("docstring    :", luas_persegi.__doc__.splitlines()[0])
print("luas(4)      :", luas_persegi(4))
print("help ringkas :", luas_persegi.__doc__ is not None)


# =========================================================
# 12. Lambda
# =========================================================
judul("12. Lambda")

kuadrat = lambda x: x ** 2
print("kuadrat(5)         :", kuadrat(5))

tambah = lambda a, b: a + b
print("tambah(2, 3)       :", tambah(2, 3))

angka = [3, 1, 4, 2]
print("sorted default     :", sorted(angka))
print("sorted key=-x      :", sorted(angka, key=lambda n: -n))

pasangan = [("apel", 5000), ("jeruk", 7000), ("mangga", 3000)]
print("urut harga         :", sorted(pasangan, key=lambda item: item[1]))


# =========================================================
# 13. Type Hint
# =========================================================
judul("13. Type Hint")


def kali(a: int, b: int = 2) -> int:
    """Type hint hanya petunjuk, tidak dipaksa saat runtime."""
    return a * b


print("kali(5)        :", kali(5))
print("kali(5, 3)     :", kali(5, 3))
print("kali('a', 3)   :", kali("a", 3))    # tetap jalan
print("anotasi        :", kali.__annotations__)


# =========================================================
# 14. Studi Kasus: Fungsi Validasi dan Rata-rata
# =========================================================
judul("14. Studi Kasus")


def validasi_nilai(nilai):
    """Pastikan semua nilai ada di rentang 0-100."""
    return all(0 <= n <= 100 for n in nilai)


def rata_rata(*nilai):
    """Hitung rata-rata, atau None jika kosong."""
    if not nilai:
        return None
    return sum(nilai) / len(nilai)


data = [80, 90, 75, 100]

print("data valid     :", validasi_nilai(data))
print("rata-rata      :", rata_rata(*data))
print("rata-rata kosong:", rata_rata())
