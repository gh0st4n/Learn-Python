"""
custom.py — contoh kode untuk catatan src/01Data&Algorithm/Next/01Modules/custom/custom.md

Mencakup: modul buatan sendiri, from-import dan alias, __name__
dan if __name__ == "__main__", package, dir()/__doc__/__file__,
dan importlib.reload.

Modul contoh dibuat di folder sementara agar file ini bisa
dijalankan sendiri.

Jalankan dengan:
    python3 "src/01Data&Algorithm/Next/01Modules/custom/custom.py"
"""

import importlib
import os
import runpy
import shutil
import sys
import tempfile
from pathlib import Path


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 46)
    print(teks)
    print("=" * 46)


folder = tempfile.TemporaryDirectory()
root = Path(folder.name)
sys.path.insert(0, str(root))      # folder modul harus ada di sys.path


# =========================================================
# 1. Modul pertama: file .py = modul
# =========================================================
judul("1. Modul Pertama")

# Modul sapa.py
(root / "sapa.py").write_text(
    'def halo(nama):\n'
    '    """Kembalikan sapaan untuk nama."""\n'
    '    return f"Halo, {nama}!"\n'
    '\n'
    'print("sapa.py diimport")\n',
    encoding="utf-8",
)

import sapa

print("sapa.halo('Andi'):", sapa.halo("Andi"))
print("sapa.halo('Budi'):", sapa.halo("Budi"))

# import lagi tidak menjalankan ulang isi modul
import sapa as sapa_lagi
print("modul sama?      :", sapa is sapa_lagi)


# =========================================================
# 2. from-import dan alias
# =========================================================
judul("2. from-import dan alias")

(root / "matematika.py").write_text(
    'PHI = 3.14\n'
    '\n'
    'def tambah(a, b):\n'
    '    return a + b\n'
    '\n'
    'def kali(a, b):\n'
    '    return a * b\n',
    encoding="utf-8",
)

from matematika import PHI, tambah as jumlah
import matematika as mt

print("jumlah(2, 3)     :", jumlah(2, 3))
print("PHI              :", PHI)
print("mt.kali(4, 5)    :", mt.kali(4, 5))


# =========================================================
# 3. __name__ dan if __name__ == "__main__"
# =========================================================
judul("3. __name__ dan Guard")

(root / "kalkulator.py").write_text(
    'def kali(a, b):\n'
    '    return a * b\n'
    '\n'
    'print("kalkulator diimport, __name__ =", __name__)\n'
    '\n'
    'if __name__ == "__main__":\n'
    '    print("kalkulator dijalankan langsung, 3 * 4 =", kali(3, 4))\n',
    encoding="utf-8",
)

import kalkulator
print("nilai __name__   :", kalkulator.__name__)

print("\nsekarang jalankan sebagai script:")
runpy.run_path(str(root / "kalkulator.py"), run_name="__main__")


# =========================================================
# 4. Package: folder berisi modul
# =========================================================
judul("4. Package")

alat = root / "alat"
alat.mkdir()
(alat / "__init__.py").write_text(
    '"""Package alat: kumpulan fungsi kecil."""\n'
    'from .teks import rapikan\n'
    'from .hitung import tambah\n',
    encoding="utf-8",
)
(alat / "teks.py").write_text(
    'def rapikan(teks):\n'
    '    return " ".join(teks.split())\n',
    encoding="utf-8",
)
(alat / "hitung.py").write_text(
    'def tambah(a, b):\n'
    '    return a + b\n',
    encoding="utf-8",
)

import alat
from alat import hitung, teks

print("alat.rapikan    :", alat.rapikan("  halo   dunia  "))
print("alat.tambah     :", alat.tambah(2, 3))
print("teks.rapikan    :", teks.rapikan("  a   b  "))
print("hitung.tambah   :", hitung.tambah(10, 5))
print("modul di package:", alat.__name__, teks.__name__, hitung.__name__)


# =========================================================
# 5. Melihat isi modul
# =========================================================
judul("5. Isi Modul")

print("dir(alat)       :", [n for n in dir(alat) if not n.startswith("_")])
print("__doc__         :", alat.__doc__)
print("__file__        :", os.path.basename(alat.__file__))
print("docstring fungsi:", sapa.halo.__doc__)


# =========================================================
# 6. Reload: memuat ulang modul setelah diubah
# =========================================================
judul("6. Reload")

(root / "versi.py").write_text("NILAI = 1\n", encoding="utf-8")
import versi

print("versi awal      :", versi.NILAI)

(root / "versi.py").write_text("NILAI = 2\n", encoding="utf-8")
# Hapus cache bytecode supaya perubahan file pasti terbaca
shutil.rmtree(root / "__pycache__", ignore_errors=True)
import versi as versi_lagi     # Python pakai cache, masih versi lama
print("setelah diubah  :", versi_lagi.NILAI)

versi = importlib.reload(versi)
print("setelah reload  :", versi.NILAI)

# Bersihkan folder sementara
sys.path.remove(str(root))
folder.cleanup()
