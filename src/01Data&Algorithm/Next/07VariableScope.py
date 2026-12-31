"""
07VariableScope.py — contoh kode untuk catatan src/01Data&Algorithm/Next/07VariableScope.md

Mencakup: variabel lokal dan global, LEGB, keyword global dan
nonlocal, closure, lingkup di dalam loop/if, shadowing, dan
pola yang aman.

Jalankan dengan:
    python3 "src/01Data&Algorithm/Next/07VariableScope.py"
"""


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 46)
    print(teks)
    print("=" * 46)


# =========================================================
# 1. Variabel lokal vs global
# =========================================================
judul("1. Lokal vs Global")

nilai = 100          # variabel global (di tingkat modul)


def baca_global():
    """Boleh membaca variabel global tanpa keyword."""
    print("  baca nilai global:", nilai)


def buat_lokal():
    """Variabel baru di dalam fungsi bersifat lokal."""
    nilai = 5        # ini variabel lokal, bukan global
    print("  nilai lokal     :", nilai)


baca_global()
buat_lokal()
print("nilai global tetap:", nilai)      # masih 100


def ubah_tanpa_global():
    """Coba ubah tanpa global -> Python anggap lokal -> UnboundLocalError."""
    try:
        print(nilai)
        nilai = 999   # assignment membuat `nilai` jadi lokal
    except UnboundLocalError as e:
        print("  UnboundLocalError:", e)


ubah_tanpa_global()


# =========================================================
# 2. Keyword global
# =========================================================
judul("2. Keyword global")

pengunjung = 0


def tambah_pengunjung():
    global pengunjung
    pengunjung += 1


tambah_pengunjung()
tambah_pengunjung()
print("pengunjung      :", pengunjung)     # 2


# Lebih rapi: gunakan container/mutable daripada global
statistik = {"pengunjung": 0}


def tambah_pengunjung_rapi():
    statistik["pengunjung"] += 1          # tidak perlu `global` untuk mutasi isi


tambah_pengunjung_rapi()
print("statistik       :", statistik)


# =========================================================
# 3. Lingkup di loop dan if (tidak ada block scope)
# =========================================================
judul("3. Lingkup di Loop dan if")

for i in range(3):
    sementara = i * 10

print("i setelah loop  :", i)             # 2, tetap ada
print("sementara       :", sementara)      # 20, tetap ada

if True:
    dari_if = "bocor"

print("dari_if         :", dari_if)        # tetap ada

# Tetapi variabel di dalam fungsi tetap lokal ke fungsi


# =========================================================
# 4. Enclosing dan nonlocal
# =========================================================
judul("4. Enclosing dan nonlocal")


def luar():
    hitungan = 0

    def dalam():
        nonlocal hitungan
        hitungan += 1
        return hitungan

    return dalam


penghitung = luar()
print("panggilan 1     :", penghitung())    # 1
print("panggilan 2     :", penghitung())    # 2
print("panggilan 3     :", penghitung())    # 3


# Tanpa nonlocal: hanya bisa baca, tidak bisa ubah
def luar_baca():
    pesan = "halo"

    def dalam_baca():
        print("  baca dari dalam  :", pesan)

    dalam_baca()


luar_baca()


# =========================================================
# 5. Urutan LEGB
# =========================================================
judul("5. Urutan LEGB")

x = "G"    # Global


def tes_legb():
    x = "E"    # Enclosing

    def dalam():
        x = "L"    # Local
        print("  Local duluan     :", x)

    dalam()

    def dalam2():
        print("  lalu Enclosing   :", x)

    dalam2()


tes_legb()
print("Global           :", x)
print("Built-in len     :", len([1, 2, 3]))   # B = built-in


# =========================================================
# 6. Shadowing: nama yang sama menutupi lingkup luar
# =========================================================
judul("6. Shadowing")

angka = 10


def shadow():
    angka = 99        # menutupi global di dalam fungsi ini
    print("  di dalam fungsi  :", angka)


shadow()
print("di luar fungsi    :", angka)

# Jangan menamai variabel sama dengan fungsi bawaan
# sum = 0  # jangan lakukan ini di tingkat modul!
def hitung_total(daftar):
    """Pakai nama jelas, bukan `sum`."""
    total = 0
    for n in daftar:
        total += n
    return total


print("hitung_total     :", hitung_total([1, 2, 3, 4]))


# =========================================================
# 7. Closure: fungsi mengingat lingkup saat dibuat
# =========================================================
judul("7. Closure")


def buat_pengali(faktor):
    def kali(x):
        return x * faktor     # `faktor` dari enclosing
    return kali


kali_tiga = buat_pengali(3)
kali_lima = buat_pengali(5)
print("kali_tiga(4)     :", kali_tiga(4))
print("kali_lima(4)     :", kali_lima(4))


# Akumulator dengan closure
def buat_akumulator():
    total = 0

    def tambah(n):
        nonlocal total
        total += n
        return total

    return tambah


akumulasi = buat_akumulator()
print("akumulasi 10     :", akumulasi(10))   # 10
print("akumulasi 5      :", akumulasi(5))    # 15
print("akumulasi 20     :", akumulasi(20))   # 35


# =========================================================
# 8. Jebakan: default argumen dievaluasi sekali
# =========================================================
judul("8. Default Argumen Dievaluasi Sekali")


def tambah_salah(item, wadah=[]):
    """Salah: list default dipakai bersama semua panggilan."""
    wadah.append(item)
    return wadah


print("salah panggilan 1:", tambah_salah("a"))
print("salah panggilan 2:", tambah_salah("b"))   # ikut 'a'


def tambah_benar(item, wadah=None):
    """Benar: buat list baru jika tidak diberi wadah."""
    if wadah is None:
        wadah = []
    wadah.append(item)
    return wadah


print("benar panggilan 1:", tambah_benar("a"))
print("benar panggilan 2:", tambah_benar("b"))


# =========================================================
# 9. Pola aman: hindari global yang bisa berubah
# =========================================================
judul("9. Pola Aman")


class Penghitung:
    """Simpan state di objek, bukan variabel global."""

    def __init__(self):
        self.jumlah = 0

    def tambah(self):
        self.jumlah += 1
        return self.jumlah


p = Penghitung()
print("penghitung 1    :", p.tambah())
print("penghitung 2    :", p.tambah())

# Fungsi murni: hasil hanya tergantung argumen
def diskon(harga, persen):
    return harga - harga * persen / 100


print("diskon(100000,10):", diskon(100_000, 10))
print("diskon(100000,10):", diskon(100_000, 10))   # hasil sama, mudah diuji
