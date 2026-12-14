"""
16typeannotations.py — contoh kode untuk catatan src/00Basic/16typeannotations.md

Mencakup: type hint pada fungsi dan variabel, tipe koleksi,
Optional, Union, Any, Callable, type alias, TypedDict,
dan cara membaca anotasi saat runtime.

Jalankan dengan:
    python3 src/00Basic/16typeannotations.py
"""

import inspect
import typing
from typing import Any, Callable, Optional, TypedDict


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 46)
    print(teks)
    print("=" * 46)


# =========================================================
# 1. Type Hint pada Fungsi
# =========================================================
judul("1. Type Hint pada Fungsi")


def tambah(a: int, b: int) -> int:
    """Jumlahkan dua bilangan bulat."""
    return a + b


print("tambah(2, 3)   :", tambah(2, 3))
print("anotasi        :", tambah.__annotations__)


# =========================================================
# 2. Type Hint Tetap Tidak Dipaksa
# =========================================================
judul("2. Type Hint Tidak Dipaksa")


def ulang(teks: str, kali: int) -> str:
    return teks * kali


print("ulang('ab', 3) :", ulang("ab", 3))
print("ulang(5, 2)    :", ulang(5, 2), "<- tidak error walau tipe salah")
print("tipe hasil     :", type(ulang(5, 2)).__name__)


# =========================================================
# 3. Anotasi Variabel
# =========================================================
judul("3. Anotasi Variabel")

nama: str = "Andi"
umur: int = 20
tinggi: float = 170.5
aktif: bool = True

print("nama   :", nama, type(nama).__name__)
print("umur   :", umur, type(umur).__name__)
print("tinggi :", tinggi, type(tinggi).__name__)
print("aktif  :", aktif, type(aktif).__name__)

# anotasi tanpa nilai juga sah
nilai: int
nilai = 90
print("nilai  :", nilai)


# =========================================================
# 4. Tipe Koleksi
# =========================================================
judul("4. Tipe Koleksi")


def rata_rata(angka: list[float]) -> float:
    """list[float] berarti list yang isinya float."""
    return sum(angka) / len(angka)


def hitung_kata(teks: str) -> dict[str, int]:
    """dict[str, int] berarti key str, value int."""
    hasil: dict[str, int] = {}
    for kata in teks.split():
        hasil[kata] = hasil.get(kata, 0) + 1
    return hasil


def posisi() -> tuple[int, int]:
    """tuple[int, int] berarti tepat dua int."""
    return (3, 7)


print("rata_rata      :", rata_rata([80, 90, 75]))
print("hitung_kata    :", hitung_kata("apel jeruk apel"))
print("posisi         :", posisi())


# =========================================================
# 5. Optional dan None
# =========================================================
judul("5. Optional dan None")


def cari_nama(daftar: list[str], target: str) -> Optional[str]:
    """Kembalikan nama, atau None jika tidak ketemu."""
    for nama in daftar:
        if nama == target:
            return nama
    return None


def cari_umur(data: dict[str, int], nama: str) -> int | None:
    """Bentuk modern: int | None sama dengan Optional[int]."""
    return data.get(nama)


print("cari_nama      :", cari_nama(["Andi", "Budi"], "Budi"))
print("cari_nama      :", cari_nama(["Andi", "Budi"], "Citra"))
print("cari_umur      :", cari_umur({"Andi": 20}, "Andi"))
print("cari_umur      :", cari_umur({"Andi": 20}, "Citra"))


# =========================================================
# 6. Union
# =========================================================
judul("6. Union")


def panjang_teks(nilai: str | list[str]) -> int:
    """Menerima str atau list[str]."""
    return len(nilai)


print("panjang_teks('abc')        :", panjang_teks("abc"))
print("panjang_teks(['a', 'b'])    :", panjang_teks(["a", "b"]))


def format_angka(nilai: int | float | str) -> str:
    return str(nilai)


print("format_angka(10)           :", format_angka(10))
print("format_angka(2.5)          :", format_angka(2.5))
print("format_angka('teks')       :", format_angka("teks"))


# =========================================================
# 7. Any
# =========================================================
judul("7. Any")


def cetak_apa_saja(nilai: Any) -> None:
    """Any berarti tipe apa pun, pemeriksa tipe tidak mengeluh."""
    print("  nilai :", nilai, "| tipe :", type(nilai).__name__)


for isi in [1, "dua", [3], {"k": 4}, None]:
    cetak_apa_saja(isi)


# =========================================================
# 8. Callable
# =========================================================
judul("8. Callable")


def terapkan(angka: int, fungsi: Callable[[int], int]) -> int:
    """Callable[[int], int] = fungsi yang terima int, hasil int."""
    return fungsi(angka)


print("terapkan(5, kuadrat) :", terapkan(5, lambda n: n * n))
print("terapkan(5, x10)     :", terapkan(5, lambda n: n * 10))

# Callable tanpa rincian parameter
def jalankan(fungsi: Callable[..., str]) -> str:
    return fungsi()


print("jalankan             :", jalankan(lambda: "selesai"))


# =========================================================
# 9. Type Alias
# =========================================================
judul("9. Type Alias")

Nilai = int | float
DaftarNilai = list[Nilai]
DataSiswa = dict[str, Nilai]


def total(nilai: DaftarNilai) -> Nilai:
    return sum(nilai)


def rata(nilai: DaftarNilai) -> float:
    return sum(nilai) / len(nilai)


siswa: DataSiswa = {"andi": 80, "budi": 90}
print("total          :", total([80, 90]))
print("rata           :", rata([80, 90]))
print("siswa          :", siswa)


# =========================================================
# 10. TypedDict
# =========================================================
judul("10. TypedDict")


class Siswa(TypedDict):
    nama: str
    umur: int
    aktif: bool


def tampilkan(siswa: Siswa) -> str:
    return f"{siswa['nama']} ({siswa['umur']} tahun)"


andi: Siswa = {"nama": "Andi", "umur": 20, "aktif": True}
print("tampilkan      :", tampilkan(andi))
print("key            :", list(andi.keys()))

# TypedDict tetap dict biasa saat runtime
print("tipe runtime   :", type(andi).__name__)


# =========================================================
# 11. Anotasi pada Metode
# =========================================================
judul("11. Anotasi pada Metode")


class Rekening:
    """Rekening dengan anotasi pada atribut dan metode."""

    pemilik: str
    saldo: int

    def __init__(self, pemilik: str, saldo: int = 0) -> None:
        self.pemilik = pemilik
        self.saldo = saldo

    def setor(self, jumlah: int) -> int:
        self.saldo += jumlah
        return self.saldo


rek = Rekening("Andi", 50000)
print("pemilik        :", rek.pemilik)
print("setor          :", rek.setor(25000))


# =========================================================
# 12. Anotasi untuk Struktur Bersarang
# =========================================================
judul("12. Struktur Bersarang")


def kelompokkan(data: list[dict[str, int]]) -> dict[str, list[int]]:
    """list berisi dict, hasilnya dict berisi list."""
    hasil: dict[str, list[int]] = {}
    for item in data:
        for kunci, nilai in item.items():
            hasil.setdefault(kunci, []).append(nilai)
    return hasil


data = [{"a": 1, "b": 2}, {"a": 3, "b": 4}]
print("data           :", data)
print("kelompokkan    :", kelompokkan(data))


# =========================================================
# 13. Membaca Anotasi Saat Runtime
# =========================================================
judul("13. Membaca Anotasi")


def contoh(a: int, b: str = "x", c: list[int] | None = None) -> bool:
    return True


print("__annotations__ :", contoh.__annotations__)
print("signature       :", inspect.signature(contoh))
print("get_type_hints  :", typing.get_type_hints(contoh))
print("jumlah param    :", len(inspect.signature(contoh).parameters))


# =========================================================
# 14. Anotasi Tidak Menambah Waktu Jalan
# =========================================================
judul("14. Anotasi Tidak Dicek")

# Anotasi hanya disimpan sebagai metadata.
# Untuk memeriksa tipe, jalankan alat terpisah seperti mypy:
#   pip install mypy
#   mypy src/00Basic/16typeannotations.py

print("cek manual     :", isinstance(10, int))
print("type hint int  :", contoh.__annotations__["a"])


# =========================================================
# 15. Studi Kasus: Fungsi dengan Anotasi Lengkap
# =========================================================
judul("15. Studi Kasus")


def ringkas_nilai(
    nama: str,
    nilai: list[int],
    lulus: int = 75,
) -> dict[str, int | float | str | bool]:
    """Buat ringkasan nilai seorang siswa."""
    rata_nilai = sum(nilai) / len(nilai)
    return {
        "nama": nama,
        "rata": round(rata_nilai, 2),
        "tertinggi": max(nilai),
        "lulus": rata_nilai >= lulus,
    }


hasil = ringkas_nilai("Andi", [80, 90, 75])
print("hasil          :", hasil)
for kunci, isi in hasil.items():
    print(f"  {kunci:11}: {isi!r}")
