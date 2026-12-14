"""
03operator.py — contoh kode untuk catatan src/00Basic/03operator.md

Mencakup: Arithmetic, Assignment, Comparison, Logical,
Identity, Membership, dan Bitwise Operator.

Jalankan dengan:
    python3 src/00Basic/03operator.py
"""


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 46)
    print(teks)
    print("=" * 46)


# =========================================================
# 1. Arithmetic Operator (Aritmetika)
# =========================================================
judul("1. Arithmetic Operator")

a = 10
b = 3

print(f"{a} + {b}  = {a + b}")     # penjumlahan
print(f"{a} - {b}  = {a - b}")     # pengurangan
print(f"{a} * {b}  = {a * b}")     # perkalian
print(f"{a} / {b}  = {a / b}")     # pembagian (hasil selalu float)
print(f"{a} // {b} = {a // b}")    # pembagian bulat (floor)
print(f"{a} % {b}  = {a % b}")     # sisa bagi (modulo)
print(f"{a} ** {b} = {a ** b}")    # perpangkatan

# =========================================================
# 2. Assignment Operator (Penugasan)
# =========================================================
judul("2. Assignment Operator")

x = 10
print("awal      :", x)

x += 5
print("x += 5    :", x)   # 15
x -= 3
print("x -= 3    :", x)   # 12
x *= 2
print("x *= 2    :", x)   # 24
x //= 5
print("x //= 5   :", x)   # 4
x **= 2
print("x **= 2   :", x)   # 16
x %= 5
print("x %= 5    :", x)   # 1

# =========================================================
# 3. Comparison Operator (Perbandingan)
# =========================================================
judul("3. Comparison Operator")

nilai = 80

print("nilai == 80 :", nilai == 80)
print("nilai != 80 :", nilai != 80)
print("nilai > 75  :", nilai > 75)
print("nilai < 75  :", nilai < 75)
print("nilai >= 80 :", nilai >= 80)
print("nilai <= 79 :", nilai <= 79)

# =========================================================
# 4. Logical Operator (Logika)
# =========================================================
judul("4. Logical Operator")

umur = 20
punya_ktp = True

print("umur >= 17 and punya_ktp :", umur >= 17 and punya_ktp)
print("umur < 17 or punya_ktp   :", umur < 17 or punya_ktp)
print("not punya_ktp            :", not punya_ktp)

# =========================================================
# 5. Identity Operator (Identitas)
# =========================================================
judul("5. Identity Operator")

list_a = [1, 2, 3]
list_b = [1, 2, 3]
list_c = list_a

print("list_a == list_b  :", list_a == list_b)   # isi sama -> True
print("list_a is list_b  :", list_a is list_b)   # objek beda -> False
print("list_a is list_c  :", list_a is list_c)   # objek sama -> True
print("list_a is not list_b :", list_a is not list_b)

# `is` paling aman dipakai untuk None
kosong = None
print("kosong is None    :", kosong is None)

# =========================================================
# 6. Membership Operator (Keanggotaan)
# =========================================================
judul("6. Membership Operator")

buah = ["Apel", "Anggur", "Semangka"]

print('"Apel" in buah       :', "Apel" in buah)
print('"Mangga" in buah     :', "Mangga" in buah)
print('"Mangga" not in buah :', "Mangga" not in buah)
print('"ngg" in "Anggur"    :', "ngg" in "Anggur")   # substring

# =========================================================
# 7. Bitwise Operator (Biner)
# =========================================================
judul("7. Bitwise Operator")

m = 6   # 110
n = 3   # 011

print(f"{m} & {n}  = {m & n}    (AND  -> 010)")
print(f"{m} | {n}  = {m | n}    (OR   -> 111)")
print(f"{m} ^ {n}  = {m ^ n}    (XOR  -> 101)")
print(f"~{m}     = {~m}   (NOT  -> -(6 + 1))")
print(f"{m} << 1 = {m << 1}   (geser kiri, kali 2)")
print(f"{m} >> 1 = {m >> 1}    (geser kanan, bagi 2)")

print("biner 6 :", bin(m))
print("biner 3 :", bin(n))

# =========================================================
# 8. Urutan Prioritas Operator
# =========================================================
judul("8. Prioritas Operator")

print("2 + 3 * 4       =", 2 + 3 * 4)         # 14
print("(2 + 3) * 4     =", (2 + 3) * 4)       # 20
print("2 ** 3 ** 2     =", 2 ** 3 ** 2)       # 512 (kanan ke kiri)
print("True or False and False =", True or False and False)  # True
