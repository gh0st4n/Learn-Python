"""
07loop.py — contoh kode untuk catatan src/00Basic/07loop.md

Mencakup: for, range, while, break/continue, loop else,
nested loop, enumerate, zip, iterasi dict.

Jalankan dengan:
    python3 src/00Basic/07loop.py
"""


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 46)
    print(teks)
    print("=" * 46)


# =========================================================
# 1. For Loop
# =========================================================
judul("1. For Loop")

buah = ["Apel", "Anggur", "Semangka"]

for item in buah:
    print(item)

print("--- string ---")
for huruf in "ABC":
    print(huruf)

# =========================================================
# 2. Range
# =========================================================
judul("2. Range")

print("range(5)      :", list(range(5)))
print("range(1, 5)   :", list(range(1, 5)))
print("range(0,10,2) :", list(range(0, 10, 2)))
print("range(5,0,-1) :", list(range(5, 0, -1)))

for i in range(10, 0, -2):
    print(i)

# =========================================================
# 3. While Loop
# =========================================================
judul("3. While Loop")

hitung = 0

while hitung < 3:
    print("hitung:", hitung)
    hitung += 1

# Kondisi langsung False -> blok tidak jalan
sisa = 0
while sisa > 0:
    print("baris ini tidak pernah jalan")
    sisa -= 1
print("selesai, sisa:", sisa)

# =========================================================
# 4. Break, Continue, Pass
# =========================================================
judul("4. Break / Continue / Pass")

print("--- break di i == 3 ---")
for i in range(10):
    if i == 3:
        break
    print(i)

print("--- continue saat i genap ---")
for i in range(5):
    if i % 2 == 0:
        continue
    print(i)

for i in range(3):
    pass    # blok kosong, tidak melakukan apa pun
print("pass selesai")

# =========================================================
# 5. Else pada Loop
# =========================================================
judul("5. Else pada Loop")


def cari_item(data, target):
    """Cetak hasil pencarian memakai for-else."""
    for item in data:
        if item == target:
            print("Ketemu:", item)
            break
    else:
        print(target, "tidak ada di daftar")


cari_item(buah, "Anggur")
cari_item(buah, "Mangga")

# While-else: else jalan karena loop selesai normal
n = 0
while n < 2:
    n += 1
else:
    print("while selesai normal, n =", n)

# =========================================================
# 6. Nested Loop
# =========================================================
judul("6. Nested Loop")

for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i} x {j} = {i * j}")

# Pola segitiga
for baris in range(1, 5):
    print("*" * baris)

# Label keluar dari dua loop sekaligus
print("--- keluar dari 2 loop ---")
for i in range(3):
    for j in range(3):
        if i == 1 and j == 1:
            print("berhenti di", i, j)
            break
    else:
        continue
    break

# =========================================================
# 7. Enumerate dan Zip
# =========================================================
judul("7. Enumerate dan Zip")

for i, item in enumerate(buah):
    print(i, item)

print("--- start=1 ---")
for i, item in enumerate(buah, start=1):
    print(i, item)

nama = ["Budi", "Andi", "Citra"]
umur = [20, 21]

print("--- zip (ikut yang terpendek) ---")
for n, u in zip(nama, umur):
    print(n, u)

# =========================================================
# 8. Iterasi Dict
# =========================================================
judul("8. Iterasi Dict")

siswa = {"Budi": 85, "Andi": 90}

print("keys   :", list(siswa))
print("values :", list(siswa.values()))
print("items  :", list(siswa.items()))

for nama, nilai in siswa.items():
    print(nama, "->", nilai)

# Hapus aman: ulangi salinan kuncinya
for nama in list(siswa):
    if siswa[nama] < 90:
        del siswa[nama]
print("setelah hapus:", siswa)

# =========================================================
# 9. Fungsi Bantu
# =========================================================
judul("9. Reversed, Sorted, Sum, Max, Min")

angka = [3, 1, 4, 2]

print("reversed :", list(reversed(angka)))
print("sorted   :", list(sorted(angka)))
print("sum      :", sum(angka))
print("max, min :", max(angka), min(angka))

for n in sorted(angka):
    print(n)

# =========================================================
# 10. While True dengan Break
# =========================================================
judul("10. While True")

daftar_input = ["start", "help", "stop"]

for teks in daftar_input:      # ganti dengan input() di program nyata
    print("input:", teks)
    if teks == "stop":
        print("berhenti")
        break

# =========================================================
# 11. Contoh Nyata: Total Belanja
# =========================================================
judul("11. Contoh Nyata: Total Belanja")

belanja = [
    ("Apel", 12000, 2),
    ("Anggur", 25000, 1),
    ("Semangka", 8000, 3),
]

total = 0
for nama_barang, harga, jumlah in belanja:
    subtotal = harga * jumlah
    total += subtotal
    print(f"{nama_barang:<10} {harga:>6} x {jumlah} = {subtotal:>7}")

print("-" * 34)
print(f"{'TOTAL':<10} {'':>17} = {total:>7}")
