"""
06conditionals.py — contoh kode untuk catatan src/00Basic/06conditionals.md

Mencakup: if/elif/else, truthy-falsy, operator logika,
nested if, ternary, match/case, dan pass.

Jalankan dengan:
    python3 src/00Basic/06conditionals.py
"""

import sys


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 46)
    print(teks)
    print("=" * 46)


# =========================================================
# 1. If / Elif / Else
# =========================================================
judul("1. If / Elif / Else")

nilai = 85

if nilai >= 90:
    print("Nilai: A")
elif nilai >= 80:
    print("Nilai: B")
else:
    print("Terus Belajar")

# Urutan penting: Python berhenti di cabang pertama yang True
skor = 95

if skor >= 60:
    print("skor 95 -> cabang >= 60 (kondisi longgar dicek lebih dulu)")
elif skor >= 90:
    print("skor 95 -> cabang >= 90 (tidak pernah jalan)")

if skor >= 90:
    print("skor 95 -> cabang >= 90 (kondisi ketat dicek lebih dulu)")

# =========================================================
# 2. Truthy dan Falsy
# =========================================================
judul("2. Truthy dan Falsy")

nilai_falsy = [0, 0.0, "", [], (), {}, None, False]

for v in nilai_falsy:
    print(f"{repr(v):>6} -> {bool(v)}")

nama = ""
if nama:
    print("Halo", nama)
else:
    print("Nama masih kosong")

data = [1, 2, 3]
if data:
    print("data ada isinya, jumlah:", len(data))

kosong = None
if kosong is None:
    print("kosong is None :", kosong is None)

# =========================================================
# 3. Operator Logika
# =========================================================
judul("3. Operator Logika")

umur = 20
punya_ktp = True

if umur >= 17 and punya_ktp:
    print("Boleh masuk")
else:
    print("Tidak boleh masuk")

if umur < 17 or not punya_ktp:
    print("Ada syarat yang tidak terpenuhi")

print("not punya_ktp :", not punya_ktp)

# Chained comparison
nilai = 85
print("0 <= nilai <= 100 :", 0 <= nilai <= 100)

# =========================================================
# 4. Percabangan Bersarang (Nested)
# =========================================================
judul("4. Nested If")

umur = 20
punya_ktp = False

if umur >= 17:
    if punya_ktp:
        print("Boleh masuk")
    else:
        print("Buat KTP dulu")
else:
    print("Belum cukup umur")

# Versi datar: lebih mudah dibaca
if umur < 17:
    print("Belum cukup umur")
elif not punya_ktp:
    print("Buat KTP dulu")
else:
    print("Boleh masuk")

# =========================================================
# 5. Ternary (If Satu Baris)
# =========================================================
judul("5. Ternary")

umur = 20
status = "dewasa" if umur >= 18 else "anak-anak"
print("umur 20 :", status)

umur = 12
status = "dewasa" if umur >= 18 else "anak-anak"
print("umur 12 :", status)

# =========================================================
# 6. Match / Case (Python 3.10+)
# =========================================================
judul("6. Match / Case")


def jalankan(perintah):
    """Contoh match/case sederhana."""
    match perintah:
        case "start":
            return "Menjalankan..."
        case "stop":
            return "Berhenti."
        case "help" | "bantuan":
            return "Bantuan: start, stop, help"
        case _:
            return "Perintah tidak dikenal"


if sys.version_info >= (3, 10):
    for cmd in ["start", "stop", "bantuan", "paused"]:
        print(f"{cmd:<8} -> {jalankan(cmd)}")

    # Pola struktur data
    def tipe(data):
        match data:
            case [x, y]:
                return f"list dua item: {x}, {y}"
            case {"nama": nama}:
                return f"dict dengan nama: {nama}"
            case str() as teks:
                return f"string: {teks}"
            case _:
                return "tipe lain"

    print(tipe([1, 2]))
    print(tipe({"nama": "Budi", "umur": 20}))
    print(tipe("halo"))
    print(tipe(3.14))
else:
    print("match/case butuh Python 3.10+, versi ini:", sys.version.split()[0])

# =========================================================
# 7. Pass
# =========================================================
judul("7. Pass")

if True:
    pass    # blok belum diisi, pass mencegah IndentationError

# =========================================================
# 8. Contoh Nyata: Cek Nilai
# =========================================================
judul("8. Contoh Nyata: Cek Nilai")


def grade(nilai):
    """Kembalikan grade berdasarkan nilai 0-100."""
    if not isinstance(nilai, (int, float)):
        return "Nilai harus angka"
    if not 0 <= nilai <= 100:
        return "Nilai di luar rentang 0-100"
    if nilai >= 90:
        return "A"
    if nilai >= 80:
        return "B"
    if nilai >= 70:
        return "C"
    return "D"


for n in [95, 85, 75, 60, 120, "abc"]:
    print(f"{str(n):>5} -> {grade(n)}")
