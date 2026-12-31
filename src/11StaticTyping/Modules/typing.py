"""
typing.py — contoh kode untuk catatan src/11StaticTyping/Modules/typing.md

Mencakup: Any, Union/Optional, Callable, TypeVar, Generic, Protocol,
TypedDict, Literal, Final, ClassVar, Annotated, TypeAlias, dan
get_type_hints().

Catatan:
- File ini bernama typing.py, sama dengan modul bawaan `typing`.
  Saat dijalankan, folder skrip dihapus dari sys.path agar `import typing`
  memakai modul bawaan Python, bukan file ini.
- Jika ingin membuat file kode lain di folder ini, lakukan hal yang sama
  atau ganti nama file ini.

Jalankan:
    python3 "src/11StaticTyping/Modules/typing.py"
"""

import os
import sys

# Folder ini berisi typing.py (file ini). Hapus dari sys.path sebelum
# mengimpor modul bawaan `typing`, supaya tidak mengimpor dirinya sendiri.
_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path = [p for p in sys.path if os.path.abspath(p or os.getcwd()) != _DIR]

from typing import (
    Annotated,
    Any,
    Callable,
    ClassVar,
    Final,
    Generic,
    Literal,
    Optional,
    Protocol,
    TypedDict,
    TypeAlias,
    TypeVar,
    Union,
    get_args,
    get_origin,
    get_type_hints,
)


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 50)
    print(teks)
    print("=" * 50)


# -----------------------------------------------------
# Contoh tipe untuk beberapa bagian
# -----------------------------------------------------
T = TypeVar("T")


class Kotak(Generic[T]):
    def __init__(self, isi: T):
        self.isi = isi

    def ambil(self) -> T:
        return self.isi


class User(TypedDict):
    nama: str
    umur: int


class BisaBicara(Protocol):
    def bicara(self) -> str: ...


class Kucing:
    def bicara(self) -> str:
        return "Meong"


Mode = Literal["cepat", "lambat"]

NamaUser: TypeAlias = str | int           # alias tipe eksplisit
tipe_koordinat = tuple[float, float]      # alias biasa


def sapa_hewan(hewan: BisaBicara) -> str:
    return hewan.bicara()


def pilih_mode(mode: Mode) -> str:
    return f"mode {mode}"


def contoh_final() -> None:
    # Final: nilai tidak boleh diubah setelah ditetapkan
    batas: Final[int] = 10
    print("batas Final:", batas)


class Konfigurasi:
    jumlah: ClassVar[int] = 3             # milik class, bukan instance

    def __init__(self, nama: str):
        self.nama: str = nama


def tukar(a: T, b: T) -> tuple[T, T]:
    return b, a


def info_tipe() -> None:
    """Menampilkan isi anotasi dengan get_type_hints()."""
    def fungsi(umur: int, nama: str | None = None) -> bool:
        return umur > 0

    print("get_type_hints:", get_type_hints(fungsi))
    print("get_origin list[int]:", get_origin(list[int]))
    print("get_args   list[int]:", get_args(list[int]))


def main():
    # -----------------------------------------------------
    # 0. Info modul typing
    # -----------------------------------------------------
    judul("0. Info Modul typing")
    print("Python       :", sys.version.split()[0])
    print("modul typing :", __import__("typing").__file__)
    print("Modul typing dipakai untuk anotasi tipe yang lebih kompleks.")
    print("Anotasi tidak dicek saat runtime; butuh mypy/pyright/pyre.")

    # -----------------------------------------------------
    # 1. Any, Union, Optional
    # -----------------------------------------------------
    judul("1. Any, Union, Optional")

    def bebas(data: Any) -> Any:              # mematikan pemeriksaan tipe
        return data

    def konversi(nilai: Union[int, str]) -> str:
        return str(nilai)

    def cari(uid: int) -> Optional[str]:      # sama dengan str | None
        return "Andi" if uid == 1 else None

    print("bebas(123)     :", bebas(123))
    print("bebas('teks')  :", bebas("teks"))
    print("konversi(10)   :", konversi(10))
    print("konversi('abc'):", konversi("abc"))
    print("cari(1)        :", cari(1))
    print("cari(2)        :", cari(2))
    print("Union[int, str] bisa ditulis singkat: int | str (Python 3.10+).")

    # -----------------------------------------------------
    # 2. Callable
    # -----------------------------------------------------
    judul("2. Callable")

    def terapkan(f: Callable[[int], int], nilai: int) -> int:
        return f(nilai)

    def tambah_1(n: int) -> int:
        return n + 1

    print("terapkan(tambah_1, 5):", terapkan(tambah_1, 5))
    print("terapkan(lambda, 5)  :", terapkan(lambda n: n * n, 5))
    print("Callable[[tipe_arg...], tipe_return].")

    # -----------------------------------------------------
    # 3. TypeVar dan Generic
    # -----------------------------------------------------
    judul("3. TypeVar dan Generic")
    k1 = Kotak[int](42)
    k2 = Kotak[str]("halo")
    print("Kotak[int]  :", k1.ambil(), type(k1.ambil()).__name__)
    print("Kotak[str]  :", k2.ambil(), type(k2.ambil()).__name__)
    print("tukar(1, 'a'):", tukar(1, "a"))
    print("TypeVar membuat fungsi/class generik yang tipe aslinya dipertahankan.")

    # -----------------------------------------------------
    # 4. TypedDict dan Literal
    # -----------------------------------------------------
    judul("4. TypedDict dan Literal")
    user: User = {"nama": "Andi", "umur": 25}
    print("user     :", user)
    print("mode     :", pilih_mode("cepat"))
    print("Literal['cepat', 'lambat'] membatasi nilai pilihan.")

    # -----------------------------------------------------
    # 5. Protocol
    # -----------------------------------------------------
    judul("5. Protocol")
    print("sapa_hewan(Kucing()):", sapa_hewan(Kucing()))
    print("Protocol = duck typing yang diperiksa static checker.")

    # -----------------------------------------------------
    # 6. Final, ClassVar, Annotated
    # -----------------------------------------------------
    judul("6. Final, ClassVar, Annotated")
    contoh_final()
    k = Konfigurasi("utama")
    print("Konfigurasi.nama :", k.nama)
    print("jumlah ClassVar  :", Konfigurasi.jumlah)

    Umur = Annotated[int, "rentang 0-150"]
    umur: Umur = 25
    print("Annotated        :", umur)
    print("Annotated membawa metadata untuk alat/dokumentasi.")

    # -----------------------------------------------------
    # 7. Alias tipe dan introspeksi
    # -----------------------------------------------------
    judul("7. Alias Tipe dan Introspeksi")
    print("alias koordinat  :", tipe_koordinat)
    info_tipe()

    # -----------------------------------------------------
    # 8. Ringkasan
    # -----------------------------------------------------
    judul("8. Ringkasan")
    print("Any           -> tipe bebas (matikan pemeriksaan)")
    print("Union/Optional-> pilihan tipe / boleh None")
    print("Callable      -> tipe untuk fungsi")
    print("TypeVar       -> tipe generik")
    print("Protocol      -> duck typing terstruktur")
    print("TypedDict     -> dict dengan kunci tetap")
    print("Literal       -> nilai terbatas")
    print("Final/ClassVar-> aturan khusus variabel")
    print("Annotated     -> tipe + metadata")
    print("get_type_hints-> membaca anotasi saat runtime")


if __name__ == "__main__":
    main()
