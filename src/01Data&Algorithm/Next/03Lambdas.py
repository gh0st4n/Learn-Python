"""
03Lambdas.py — contoh kode untuk catatan src/01Data&Algorithm/Next/03Lambdas.md

Mencakup: lambda dasar, lambda vs def, sorted/min/max dengan key,
map/filter/reduce, lambda di dalam fungsi, closure, late binding,
dan kapan tidak memakai lambda.

Jalankan dengan:
    python3 "src/01Data&Algorithm/Next/03Lambdas.py"
"""

from functools import reduce


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 46)
    print(teks)
    print("=" * 46)


# =========================================================
# 1. Lambda dasar
# =========================================================
judul("1. Lambda Dasar")

# format: lambda parameter: ekspresi
kuadrat = lambda x: x * x
tambah = lambda a, b: a + b
sapa = lambda nama: f"Halo, {nama}!"

print("kuadrat(5)       :", kuadrat(5))        # 25
print("tambah(2, 3)     :", tambah(2, 3))      # 5
print("sapa('Andi')     :", sapa("Andi"))      # Halo, Andi!
print("kuadrat tanpa nama:", (lambda x: x * x)(7))  # 49, langsung dipanggil

# Ekspresi boleh berisi percabangan ternary
nilai = lambda n: "lulus" if n >= 75 else "tidak lulus"
print("nilai(80)        :", nilai(80))
print("nilai(60)        :", nilai(60))


# =========================================================
# 2. Lambda vs def
# =========================================================
judul("2. Lambda vs def")


def kuadrat_def(x):
    return x * x


print("lambda(4)        :", kuadrat(4))
print("def(4)           :", kuadrat_def(4))
print("hasil sama?      :", kuadrat(4) == kuadrat_def(4))

# def bisa lebih dari satu baris; lambda tidak
def harga_diskon(harga, persen):
    diskon = harga * persen / 100
    return harga - diskon


print("harga_diskon     :", harga_diskon(100_000, 10))


# =========================================================
# 3. sorted, min, max dengan key
# =========================================================
judul("3. sorted / min / max dengan key")

siswa = [
    {"nama": "Andi", "nilai": 80},
    {"nama": "Budi", "nilai": 95},
    {"nama": "Citra", "nilai": 70},
]

print("urut nilai       :", [s["nama"] for s in sorted(siswa, key=lambda s: s["nilai"])])
print("tertinggi        :", max(siswa, key=lambda s: s["nilai"])["nama"])

# Urut ganda: nilai turun, lalu nama naik
urut = sorted(siswa, key=lambda s: (-s["nilai"], s["nama"]))
print("urut ganda       :", [(s["nama"], s["nilai"]) for s in urut])

# Urut kata berdasarkan panjang
kata = ["python", "go", "rust", "c"]
print("urut panjang     :", sorted(kata, key=len))
print("urut panjang kustom:", sorted(kata, key=lambda k: (len(k), k)))


# =========================================================
# 4. map, filter, reduce
# =========================================================
judul("4. map, filter, reduce")

angka = [1, 2, 3, 4, 5, 6]

print("map kuadrat      :", list(map(lambda x: x * x, angka)))
print("filter genap     :", list(filter(lambda x: x % 2 == 0, angka)))
print("reduce jumlah    :", reduce(lambda a, b: a + b, angka))

# Versi yang lebih Pythonik pakai comprehension
print("comprehension    :", [x * x for x in angka])
print("comprehension 2  :", [x for x in angka if x % 2 == 0])


# =========================================================
# 5. Lambda di dalam fungsi: key yang bisa diatur
# =========================================================
judul("5. Lambda di Dalam Fungsi")


def urutkan(data, kunci):
    """Urutkan data dengan fungsi kunci apa pun."""
    return sorted(data, key=kunci)


data = [(1, "b"), (3, "a"), (2, "c")]
print("urut angka       :", urutkan(data, lambda x: x[0]))
print("urut huruf       :", urutkan(data, lambda x: x[1]))


# =========================================================
# 6. Lambda sebagai closure
# =========================================================
judul("6. Closure")

pengali = lambda faktor: lambda x: x * faktor

kali_dua = pengali(2)
kali_sepuluh = pengali(10)

print("kali_dua(5)      :", kali_dua(5))        # 10
print("kali_sepuluh(5)  :", kali_sepuluh(5))    # 50
print("faktor diingat   :", kali_dua.__closure__[0].cell_contents)


# =========================================================
# 7. Late binding: jebakan lambda di dalam loop
# =========================================================
judul("7. Late Binding")

salah = [lambda: i for i in range(3)]
print("salah            :", [f() for f in salah])     # [2, 2, 2]

# Perbaiki dengan argumen default yang mengikat nilai saat itu
benar = [lambda i=i: i for i in range(3)]
print("benar            :", [f() for f in benar])     # [0, 1, 2]


# =========================================================
# 8. Kapan tidak pakai lambda
# =========================================================
judul("8. Kapan Tidak Pakai Lambda")

# Jelek: lambda bersarang dan sulit dibaca
hitung_gaji = lambda jam, tarif: jam * tarif + (50_000 if jam > 40 else 0)
print("lambda gaji      :", hitung_gaji(45, 20_000))


# Lebih jelas: def dengan nama dan docstring
def hitung_gaji_def(jam, tarif):
    """Hitung gaji, lembur di atas 40 jam dapat tambahan 50.000."""
    lembur = 50_000 if jam > 40 else 0
    return jam * tarif + lembur


print("def gaji         :", hitung_gaji_def(45, 20_000))

# Contoh pemakaian wajar: operator di dict
operasi = {
    "tambah": lambda a, b: a + b,
    "kurang": lambda a, b: a - b,
    "kali": lambda a, b: a * b,
}
print("operasi['kali']  :", operasi["kali"](6, 7))
