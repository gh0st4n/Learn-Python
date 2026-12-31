"""
01Modules.py — contoh kode untuk catatan src/01Data&Algorithm/Next/01Modules/01Modules.md

Mencakup: import math, alias dan from-import, random, datetime,
json, os/sys, dir()/help(), serta modul buatan sendiri.

Jalankan dengan:
    python3 "src/01Data&Algorithm/Next/01Modules/01Modules.py"
"""

import json
import math
import os
import random
import sys
from datetime import date, timedelta

import importlib


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 46)
    print(teks)
    print("=" * 46)


# =========================================================
# 1. import math: modul bawaan Python
# =========================================================
judul("1. import math")

print("math.sqrt(16)   :", math.sqrt(16))          # 4.0
print("math.pi         :", round(math.pi, 4))     # 3.1416
print("math.floor(3.7) :", math.floor(3.7))       # 3
print("math.ceil(3.2)  :", math.ceil(3.2))        # 4
print("math.factorial(5):", math.factorial(5))    # 120


# =========================================================
# 2. Alias dan from-import
# =========================================================
judul("2. Alias dan from-import")

import math as m                 # alias: math jadi m
from math import sqrt, pi        # ambil nama tertentu saja

print("m.sqrt(25)      :", m.sqrt(25))            # 5.0
print("sqrt(25)        :", sqrt(25))              # 5.0
print("pi              :", round(pi, 4))         # 3.1416


# =========================================================
# 3. random: angka acak
# =========================================================
judul("3. random")

random.seed(42)                  # seed tetap -> hasil sama tiap run
print("random.randint(1, 100):", random.randint(1, 100))
print("random.random()       :", round(random.random(), 4))
print("random.choice         :", random.choice(["batu", "kertas", "gunting"]))

kartu = [1, 2, 3, 4, 5]
random.shuffle(kartu)
print("setelah shuffle       :", kartu)


# =========================================================
# 4. datetime: tanggal dan waktu
# =========================================================
judul("4. datetime")

awal = date(2026, 1, 1)
print("awal            :", awal)                  # 2026-01-01
print("isoformat()     :", awal.isoformat())
print("tambah 30 hari  :", awal + timedelta(days=30))
print("selisih hari    :", (date(2026, 12, 31) - awal).days)


# =========================================================
# 5. json: tukar data dengan teks
# =========================================================
judul("5. json")

siswa = {"nama": "Andi", "nilai": [80, 90, 75], "aktif": True}

teks = json.dumps(siswa, indent=2)
print("dumps:\n" + teks)

kembali = json.loads(teks)
print("loads nama      :", kembali["nama"])
print("sama dengan asli:", kembali == siswa)


# =========================================================
# 6. os dan sys: info sistem dan environment
# =========================================================
judul("6. os dan sys")

print("os.path.join    :", os.path.join("data", "file.txt"))
print("os.path.basename:", os.path.basename("/home/user/catatan.txt"))
print("python          :", sys.version_info.major, ".", sys.version_info.minor)
print("nama file       :", os.path.basename(sys.argv[0]))
print("jumlah sys.path :", len(sys.path), "folder")


# =========================================================
# 7. dir() dan help(): melihat isi modul
# =========================================================
judul("7. dir() dan help()")

print("isi math (5 awal):", [nama for nama in dir(math) if not nama.startswith("_")][:5])
print("docstring sqrt   :", math.sqrt.__doc__.splitlines()[0])
print("docstring randint:", random.randint.__doc__.splitlines()[0])


# =========================================================
# 8. Modul buatan sendiri
# =========================================================
judul("8. Modul Buatan Sendiri")

# Modul = file .py. Di sini dibuat folder sementara supaya contoh
# bisa berjalan sendiri tanpa file tambahan.
import tempfile

with tempfile.TemporaryDirectory() as folder:
    with open(os.path.join(folder, "sapa.py"), "w") as f:
        f.write('def halo(nama):\n')
        f.write('    return f"Halo, {nama}!"\n')
        f.write('\n')
        f.write('if __name__ == "__main__":\n')
        f.write('    print("sapa.py dijalankan langsung")\n')

    sys.path.insert(0, folder)      # folder modul harus ada di sys.path
    sapa = importlib.import_module("sapa")
    print("sapa.halo('Andi'):", sapa.halo("Andi"))
    print("sapa.__name__    :", sapa.__name__)
    sys.path.remove(folder)

print("modul ini sendiri  :", "__name__ =", __name__)
print("jika dijalankan langsung, __name__ == '__main__':", __name__ == "__main__")
