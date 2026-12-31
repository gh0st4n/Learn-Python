"""
06RegularExpressions.py — contoh kode untuk catatan src/01Data&Algorithm/Next/06RegularExpressions.md

Mencakup: search/match/fullmatch, findall/finditer, kelas karakter,
kuantifier, anchor, grup, named group, sub/split, flag, greedy vs
lazy, compile, dan validasi sederhana.

Jalankan dengan:
    python3 "src/01Data&Algorithm/Next/06RegularExpressions.py"
"""

import re


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 46)
    print(teks)
    print("=" * 46)


# =========================================================
# 1. search, match, fullmatch
# =========================================================
judul("1. search, match, fullmatch")

teks = "Nomor saya 0812-3456-7890, hubungi sore."

print("search  '0812'  :", re.search(r"0812", teks).group())
print("search  '9999'  :", re.search(r"9999", teks))          # None

print("match   'Nomor' :", re.match(r"Nomor", teks).group())  # cocok di awal
print("match   'saya'  :", re.match(r"saya", teks))           # None, bukan di awal

print("fullmatch angka :", re.fullmatch(r"\d+", "12345").group())  # cocok penuh
print("fullmatch campur:", re.fullmatch(r"\d+", "123a"))           # None


# =========================================================
# 2. findall dan finditer
# =========================================================
judul("2. findall dan finditer")

teks = "Hubungi 0812-3456-7890 atau 0821-1111-2222 malam ini."

# findall: list semua kecocokan
print("findall nomor   :", re.findall(r"\d{4}-\d{4}-\d{4}", teks))

# finditer: iterator match object, ada posisi (span)
for m in re.finditer(r"\d{4}-\d{4}-\d{4}", teks):
    print(f"  {m.group()} di posisi {m.start()}..{m.end()}")

# findall dengan satu grup: hasilnya list isi grup
print("findall grup    :", re.findall(r"(\d{4})-\d{4}-\d{4}", teks))


# =========================================================
# 3. Kelas karakter dan kuantifier
# =========================================================
judul("3. Kelas Karakter dan Kuantifier")

print(r"\d+          :", re.findall(r"\d+", "ada 12 dan 345"))
print(r"\w+          :", re.findall(r"\w+", "kata_1! kata-2"))
print(r"\s+          :", len(re.findall(r"\s+", "a b  c   d")), "spasi berkelompok")
print(r"[aeiou]      :", re.findall(r"[aeiou]", "belajar python"))
print(r"[^aeiou]     :", re.findall(r"[^aeiou\s]", "abcde"))
print(r"[A-Z][a-z]+  :", re.findall(r"[A-Z][a-z]+", "Andi dan Budi pergi"))
print(r"[0-9]{2,4}   :", re.findall(r"\b\d{2,4}\b", "1 22 333 4444 55555"))

# Kuantifier
print("a*           :", re.findall(r"a*", "baaac"))    # termasuk string kosong
print("a+           :", re.findall(r"a+", "baaac"))     # 1 atau lebih
print("a?           :", re.findall(r"a?", "baaac"))     # 0 atau 1
print("a{2}         :", re.findall(r"a{2}", "baaac"))   # tepat 2
print("a{2,}        :", re.findall(r"a{2,}", "baaac"))  # 2 atau lebih


# =========================================================
# 4. Anchor dan grup
# =========================================================
judul("4. Anchor dan Grup")

baris = "awal tengah akhir"

print("^awal        :", bool(re.search(r"^awal", baris)))     # True
print("akhir$       :", bool(re.search(r"akhir$", baris)))    # True
print(r"\bakhir\b   :", re.findall(r"\bakhir\b", baris))       # kata utuh

# Tanggal dd-mm-yyyy -> ambil tiga grup
m = re.search(r"(\d{2})-(\d{2})-(\d{4})", "tanggal 17-08-2026")
print("grup 1 (hari):", m.group(1))
print("grup 2 (bln) :", m.group(2))
print("grup 3 (thn) :", m.group(3))
print("semua grup   :", m.groups())

# Alternasi |
print("alternasi    :", re.findall(r"kucing|anjing", "kucing dan anjing main"))


# =========================================================
# 5. Named group
# =========================================================
judul("5. Named Group")

pola = r"(?P<hari>\d{2})-(?P<bulan>\d{2})-(?P<tahun>\d{4})"
m = re.search(pola, "tanggal 17-08-2026")

print("hari         :", m.group("hari"))
print("bulan        :", m.group("bulan"))
print("tahun        :", m.group("tahun"))
print("as dict      :", m.groupdict())

# Referensi balik: kata ulang seperti "sama sama"
print("kata ulang   :", re.findall(r"\b(\w+)\s+\1\b", "sama sama sekali tidak tidak"))


# =========================================================
# 6. sub dan split
# =========================================================
judul("6. sub dan split")

print("sub angka    :", re.sub(r"\d", "#", "kode 1234"))
print("sub grup     :", re.sub(r"(\w+)@(\w+)\.com", r"\1 [at] \2.com", "andi@mail.com"))

print("split koma   :", re.split(r",\s*", "apel, jeruk,  mangga"))
print("split jenis  :", re.split(r"[,;]", "apel, jeruk; mangga"))

# sub dengan fungsi
def ganti_kapital(m):
    return m.group().upper()


print("sub fungsi   :", re.sub(r"\b\w+\b", ganti_kapital, "halo dunia"))


# =========================================================
# 7. Flag
# =========================================================
judul("7. Flag")

print("tanpa IGNORECASE:", re.findall(r"python", "Python dan PYTHON"))
print("IGNORECASE      :", re.findall(r"python", "Python dan PYTHON", re.I))

teks_multi = "baris1\nbaris2\nbaris3"
print("MULTILINE ^     :", re.findall(r"^baris\d", teks_multi, re.M))

# Verbose: pola bisa ditulis multi-baris dan diberi komentar
pola_tanggal = re.compile(
    r"""
    (?P<hari>\d{2})   # tanggal
    -
    (?P<bulan>\d{2})  # bulan
    -
    (?P<tahun>\d{4})  # tahun
    """,
    re.VERBOSE,
)
print("VERBOSE         :", pola_tanggal.search("17-08-2026").groupdict())

print("DOTALL          :", re.findall(r"baris1.baris2", teks_multi, re.S))


# =========================================================
# 8. Greedy vs lazy
# =========================================================
judul("8. Greedy vs Lazy")

teks = "<b>satu</b> dan <b>dua</b>"

# Greedy: ambil sebanyak mungkin -> satu kecocokan besar
print("greedy  .*  :", re.findall(r"<b>.*</b>", teks))
# Lazy: ambil sesedikit mungkin -> dua kecocokan kecil
print("lazy    .*? :", re.findall(r"<b>.*?</b>", teks))


# =========================================================
# 9. compile dan validasi sederhana
# =========================================================
judul("9. compile dan Validasi")

pola_email = re.compile(r"^[\w.+-]+@[\w-]+\.[\w.-]+$")

for email in ["andi@mail.com", "budi@kampus.ac.id", "salah@", "bukan-email"]:
    status = "valid" if pola_email.fullmatch(email) else "tidak valid"
    print(f"{email:20s}: {status}")

pola_telepon = re.compile(r"^08\d{2}-\d{4}-\d{4}$")
print("telepon valid   :", bool(pola_telepon.fullmatch("0812-3456-7890")))
print("telepon salah   :", bool(pola_telepon.fullmatch("0812-3456")))

# Mengintip hasil match object
m = re.search(r"(?P<user>\w+)@(?P<domain>[\w.]+)", "email: citra@mail.com")
print("user / domain   :", m.group("user"), "/", m.group("domain"))
print("span            :", m.span())
