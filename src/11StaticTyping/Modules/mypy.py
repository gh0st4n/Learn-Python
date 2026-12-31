"""
mypy.py — contoh kode untuk catatan src/11StaticTyping/Modules/mypy.md

Mencakup: anotasi tipe yang benar, Optional dan narrowing, koleksi,
TypedDict, dataclass, Protocol, Callable, dan contoh kode yang lolos
di Python tetapi ditolak mypy.

Catatan:
- Skrip ini tetap jalan tanpa mypy terpasang.
- Jika mypy terpasang (lewat `pip install mypy`), bagian 7 akan menjalankan
  mypy pada file sementara dan menampilkan pesan errornya.

Jalankan:
    python3 "src/11StaticTyping/Modules/mypy.py"
"""

import os
import shutil
import subprocess
import sys
import tempfile

# Folder ini berisi file bernama typing.py (materi). Saat skrip dijalankan
# dari folder yang sama, file itu menutupi modul bawaan `typing`.
# Hapus folder skrip dari sys.path agar `import typing` memakai modul Python.
_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path = [p for p in sys.path if os.path.abspath(p or os.getcwd()) != _DIR]

from dataclasses import dataclass
from typing import Callable, Optional, Protocol, TypedDict


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 50)
    print(teks)
    print("=" * 50)


# -----------------------------------------------------
# Fungsi yang dipakai beberapa bagian
# -----------------------------------------------------
def tambah(a: int, b: int) -> int:
    return a + b


def salam(nama: str) -> str:
    return f"Halo, {nama}!"


def cari_user(user_id: int) -> Optional[str]:
    if user_id == 1:
        return "Andi"
    return None


class User(TypedDict):
    nama: str
    umur: int


@dataclass
class Titik:
    x: float
    y: float
    label: str = "titik"


class BisaBicara(Protocol):
    def bicara(self) -> str: ...


class Kucing:
    def bicara(self) -> str:
        return "Meong"


class Anjing:
    def bicara(self) -> str:
        return "Guk"


def sapa_hewan(hewan: BisaBicara) -> str:
    return hewan.bicara()


def terapkan(f: Callable[[int], int], nilai: int) -> int:
    return f(nilai)


def main():
    # -----------------------------------------------------
    # 0. Info mypy
    # -----------------------------------------------------
    judul("0. Info Mypy")
    print("Python      :", sys.version.split()[0])
    mypy_path = shutil.which("mypy")
    print("mypy CLI    :", mypy_path if mypy_path else "tidak terpasang")
    if not mypy_path:
        try:
            import mypy  # noqa: F401
            print("modul mypy  : ada")
        except ImportError:
            print("modul mypy  : tidak terpasang")
    print("Mypy memeriksa anotasi tipe sebelum program dijalankan.")
    print("Tanpa mypy, Python tetap menjalankan kode seperti biasa.")

    # -----------------------------------------------------
    # 1. Anotasi fungsi yang benar
    # -----------------------------------------------------
    judul("1. Anotasi Fungsi yang Benar")
    print("tambah(2, 3)       :", tambah(2, 3))
    print("salam('Andi')      :", salam("Andi"))
    print("tipe anotasi hanya petunjuk; Python tidak memeriksa saat runtime.")

    # -----------------------------------------------------
    # 2. Optional dan narrowing
    # -----------------------------------------------------
    judul("2. Optional dan Narrowing")
    for uid in (1, 2):
        nama = cari_user(uid)
        if nama is not None:                 # narrowing: mypy tahu ini str
            print(f"user {uid}:", nama.upper())
        else:
            print(f"user {uid}: tidak ditemukan")

    print("Tanpa cek None, mypy menolak nama.upper() karena bisa None.")

    # -----------------------------------------------------
    # 3. Koleksi beranotasi
    # -----------------------------------------------------
    judul("3. Koleksi Beranotasi")
    angka: list[int] = [1, 2, 3, 4]
    nilai: dict[str, int] = {"Andi": 90, "Budi": 85}
    unik: set[str] = {"a", "b"}
    pasangan: tuple[int, str] = (1, "satu")

    print("list     :", angka)
    print("dict     :", nilai)
    print("set      :", sorted(unik))
    print("tuple    :", pasangan)
    print("total    :", sum(angka))

    # -----------------------------------------------------
    # 4. TypedDict dan dataclass
    # -----------------------------------------------------
    judul("4. TypedDict dan Dataclass")
    user: User = {"nama": "Andi", "umur": 25}
    print("user     :", user["nama"], user["umur"])

    titik = Titik(1.0, 2.0)
    print("titik    :", titik)
    print("label    :", titik.label)

    # -----------------------------------------------------
    # 5. Protocol dan Callable
    # -----------------------------------------------------
    judul("5. Protocol dan Callable")
    print("Kucing   :", sapa_hewan(Kucing()))
    print("Anjing   :", sapa_hewan(Anjing()))

    print("Callable :", terapkan(lambda n: n * n, 5))
    print("Protocol memungkinkan duck typing yang tetap diperiksa mypy.")

    # -----------------------------------------------------
    # 6. Kode yang lolos di Python tetapi ditolak mypy
    # -----------------------------------------------------
    judul("6. Lolos di Python, Ditolak Mypy")
    print("tambah('1', '2')   :", tambah("1", "2"))     # type: ignore[arg-type]
    print("hasilnya string '12', bukan 3.")
    print("Mypy akan melaporkan: Argument 1 to 'tambah' has incompatible type 'str'.")
    print("Kita menandai baris di atas dengan '# type: ignore[...]' agar mypy diam.")
    print("Di kode nyata, perbaiki tipenya, jangan langsung di-ignore.")

    # -----------------------------------------------------
    # 7. Jalankan mypy jika tersedia
    # -----------------------------------------------------
    judul("7. Menjalankan Mypy")
    contoh = """\
def kali(a: int, b: int) -> int:
    return a * b


hasil: int = kali(1, "2")
"""
    if mypy_path:
        with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False) as f:
            f.write(contoh)
            nama_file = f.name
        r = subprocess.run(
            [mypy_path, nama_file],
            capture_output=True,
            text=True,
        )
        print("keluaran mypy:")
        print(r.stdout.strip() or "(kosong)")
        if r.stderr.strip():
            print("stderr:", r.stderr.strip())
    else:
        print("mypy belum terpasang. Pasang dengan: pip install mypy")
        print("Jika sudah terpasang, keluaran kira-kira:")
        print("  error: Argument 2 to \"kali\" has incompatible type \"str\"; expected \"int\"")
        print("  Found 1 error in 1 file")
    print("Di proyek nyata: mypy app.py  atau  mypy src")

    # -----------------------------------------------------
    # 8. Ringkasan
    # -----------------------------------------------------
    judul("8. Ringkasan")
    print("Anotasi tipe       -> petunjuk untuk manusia dan mypy")
    print("Optional[T]        -> T atau None, cek dengan 'is not None'")
    print("list[int], dict    -> koleksi beranotasi (Python 3.9+)")
    print("TypedDict/dataclass-> struktur data beranotasi")
    print("Protocol/Callable  -> tipe untuk objek dan fungsi")
    print("# type: ignore      -> seperlunya saja")
    print("Jalankan mypy di CI: mypy app.py, mypy src")


if __name__ == "__main__":
    main()
