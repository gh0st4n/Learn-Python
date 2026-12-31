"""
pyre.py — contoh kode untuk catatan src/11StaticTyping/Modules/pyre.md

Mencakup: anotasi tipe, Optional dan narrowing, koleksi, TypedDict,
dataclass, Protocol, Callable, kode yang lolos di Python tetapi
ditolak pyre, dan percobaan menjalankan pyre bila tersedia.

Catatan:
- Skrip ini tetap jalan tanpa pyre terpasang.
- pyre adalah package pihak ketiga: pip install pyre-check
- Folder ini berisi typing.py (materi) yang menutupi modul bawaan `typing`.
  Folder skrip dihapus dari sys.path agar impor tetap benar.

Jalankan:
    python3 "src/11StaticTyping/Modules/pyre.py"
"""

import os
import shutil
import subprocess
import sys
import tempfile

_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path = [p for p in sys.path if os.path.abspath(p or os.getcwd()) != _DIR]

from dataclasses import dataclass
from typing import Callable, Optional, Protocol, TypedDict


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 50)
    print(teks)
    print("=" * 50)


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


def sapa_hewan(hewan: BisaBicara) -> str:
    return hewan.bicara()


def terapkan(f: Callable[[int], int], nilai: int) -> int:
    return f(nilai)


def main():
    # -----------------------------------------------------
    # 0. Info pyre
    # -----------------------------------------------------
    judul("0. Info Pyre")
    print("Python      :", sys.version.split()[0])
    pyre_path = shutil.which("pyre")
    print("pyre CLI    :", pyre_path if pyre_path else "tidak terpasang")
    if pyre_path:
        r = subprocess.run([pyre_path, "--version"], capture_output=True, text=True)
        print("versi       :", (r.stdout or r.stderr).strip())
    else:
        print("Pasang      : pip install pyre-check")
    print("Pyre memeriksa anotasi tipe sebelum program dijalankan.")
    print("Tanpa pyre, Python tetap menjalankan kode seperti biasa.")

    # -----------------------------------------------------
    # 1. Anotasi fungsi yang benar
    # -----------------------------------------------------
    judul("1. Anotasi Fungsi yang Benar")
    print("tambah(2, 3)       :", tambah(2, 3))
    print("salam('Andi')      :", salam("Andi"))
    print("Anotasi tipe tidak mengubah hasil saat runtime.")

    # -----------------------------------------------------
    # 2. Optional dan narrowing
    # -----------------------------------------------------
    judul("2. Optional dan Narrowing")
    for uid in (1, 2):
        nama = cari_user(uid)
        if nama is not None:                 # narrowing: di sini nama str
            print(f"user {uid}:", nama.upper())
        else:
            print(f"user {uid}: tidak ditemukan")
    print("Tanpa cek None, pyre menolak nama.upper() karena bisa None.")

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
    print("Callable :", terapkan(lambda n: n * n, 5))
    print("Protocol memungkinkan duck typing yang tetap diperiksa pyre.")

    # -----------------------------------------------------
    # 6. Kode yang lolos di Python tetapi ditolak pyre
    # -----------------------------------------------------
    judul("6. Lolos di Python, Ditolak Pyre")
    print("tambah('1', '2')   :", tambah("1", "2"))     # type: ignore[arg-type]
    print("hasilnya string '12', bukan 3.")
    print("Pyre akan melaporkan argumen bertipe str, padahal diminta int.")
    print("Baris di atas ditandai '# type: ignore[...]' agar checker diam.")
    print("Di kode nyata, perbaiki tipenya, jangan langsung di-ignore.")

    # -----------------------------------------------------
    # 7. Jalankan pyre jika tersedia
    # -----------------------------------------------------
    judul("7. Menjalankan Pyre")
    contoh = """\
def kali(a: int, b: int) -> int:
    return a * b


hasil: int = kali(1, "2")
"""
    if pyre_path:
        with tempfile.TemporaryDirectory() as folder:
            path_file = os.path.join(folder, "contoh.py")
            with open(path_file, "w", encoding="utf-8") as f:
                f.write(contoh)
            r = subprocess.run(
                [pyre_path, "check"],
                cwd=folder,
                capture_output=True,
                text=True,
                timeout=60,
            )
            print("keluaran pyre check:")
            print((r.stdout + r.stderr).strip() or "(kosong)")
    else:
        print("pyre belum terpasang. Pasang dengan: pip install pyre-check")
        print("Di proyek nyata: pyre init  lalu  pyre check")
        print("Jika ada error tipe, pyre menampilkan file, baris, dan pesan error.")
    print("Proyek besar bisa memakai pyre daemon atau pyre query.")

    # -----------------------------------------------------
    # 8. Ringkasan
    # -----------------------------------------------------
    judul("8. Ringkasan")
    print("Anotasi tipe       -> petunjuk untuk manusia dan pyre")
    print("Optional[T]        -> T atau None, cek dengan 'is not None'")
    print("list[int], dict    -> koleksi beranotasi (Python 3.9+)")
    print("TypedDict/dataclass-> struktur data beranotasi")
    print("Protocol/Callable  -> tipe untuk objek dan fungsi")
    print("# type: ignore      -> seperlunya saja")
    print("Perintah pyre      -> pyre init, pyre check, pyre query")


if __name__ == "__main__":
    main()
