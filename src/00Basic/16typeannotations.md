# Type Annotations

**Type annotation** (anotasi tipe) adalah tulisan yang menyatakan tipe data yang diharapkan untuk variabel, parameter, atau nilai balik fungsi.

```python
def tambah(a: int, b: int) -> int:
    return a + b
```

| Bagian | Arti |
| --- | --- |
| `a: int` | parameter `a` seharusnya `int` |
| `b: int` | parameter `b` seharusnya `int` |
| `-> int` | fungsi mengembalikan `int` |

Python **tidak memaksa** anotasi ini saat program berjalan. Anotasi adalah petunjuk untuk pembaca kode, editor, dan alat pemeriksa tipe seperti `mypy`.

Contoh lengkap yang bisa langsung dijalankan ada di [16typeannotations.py](./16typeannotations.py).

## Anotasi Tidak Dipaksa

```python
def ulang(teks: str, kali: int) -> str:
    return teks * kali


print(ulang("ab", 3))   # ababab
print(ulang(5, 2))      # 10 -> tidak error walau tipe salah
```

Jika tipe salah, Python tetap menjalankan kode. Error baru muncul kalau operasinya memang tidak bisa dijalankan.

## Anotasi Variabel

```python
nama: str = "Andi"
umur: int = 20
tinggi: float = 170.5
aktif: bool = True
```

Anotasi tanpa nilai juga sah. Ini berguna untuk atribut kelas atau variabel yang diisi nanti.

```python
nilai: int
nilai = 90
```

## Tipe Koleksi

Sejak Python 3.9, tipe bawaan bisa diberi parameter di dalam tanda kurung siku.

```python
def rata_rata(angka: list[float]) -> float:
    return sum(angka) / len(angka)


def hitung_kata(teks: str) -> dict[str, int]:
    hasil: dict[str, int] = {}
    for kata in teks.split():
        hasil[kata] = hasil.get(kata, 0) + 1
    return hasil


def posisi() -> tuple[int, int]:
    return (3, 7)
```

| Tipe | Arti |
| --- | --- |
| `list[int]` | list berisi int |
| `list[float]` | list berisi float |
| `dict[str, int]` | key str, value int |
| `set[str]` | set berisi str |
| `tuple[int, int]` | tuple tepat dua int |
| `tuple[int, ...]` | tuple berisi int, jumlah bebas |
| `frozenset[int]` | frozenset berisi int |

Sebelum Python 3.9, bentuknya `List[int]` dari modul `typing`. Bentuk huruf besar itu sekarang tidak dianjurkan.

## Optional dan None

`Optional[T]` berarti nilainya `T` atau `None`.

```python
from typing import Optional


def cari_nama(daftar: list[str], target: str) -> Optional[str]:
    for nama in daftar:
        if nama == target:
            return nama
    return None
```

Bentuk modern memakai tanda pipa:

```python
def cari_umur(data: dict[str, int], nama: str) -> int | None:
    return data.get(nama)
```

`int | None` dan `Optional[int]` artinya sama. Tanda `|` lebih pendek dan lebih jelas.

## Union

`Union` berarti salah satu dari beberapa tipe.

```python
def panjang_teks(nilai: str | list[str]) -> int:
    return len(nilai)


def format_angka(nilai: int | float | str) -> str:
    return str(nilai)
```

Bentuk lama: `Union[int, float, str]`. Bentuk baru: `int | float | str`.

## Any

`Any` berarti tipe apa pun. Pemeriksa tipe tidak akan mengeluh.

```python
from typing import Any


def cetak_apa_saja(nilai: Any) -> None:
    print(nilai, type(nilai).__name__)
```

Pakai `Any` hanya jika tipe memang tidak bisa diketahui, misalnya data dari JSON atau pustaka luar. Terlalu banyak `Any` membuat anotasi tidak berguna.

## Callable

`Callable` dipakai untuk parameter yang menerima fungsi.

```python
from typing import Callable


def terapkan(angka: int, fungsi: Callable[[int], int]) -> int:
    return fungsi(angka)


print(terapkan(5, lambda n: n * n))     # 25
```

| Bentuk | Arti |
| --- | --- |
| `Callable[[int], int]` | fungsi terima 1 int, hasil int |
| `Callable[[], str]` | fungsi tanpa parameter, hasil str |
| `Callable[..., str]` | fungsi dengan parameter bebas, hasil str |

`Callable` tanpa parameter memakai `[]`. Tiga titik `...` berarti parameternya bebas.

## Type Alias

Alias memberi nama pendek untuk tipe yang panjang.

```python
Nilai = int | float
DaftarNilai = list[Nilai]
DataSiswa = dict[str, Nilai]


def total(nilai: DaftarNilai) -> Nilai:
    return sum(nilai)
```

Manfaatnya: satu tempat untuk mengubah tipe, dan nama tipe jadi lebih mudah dibaca.

## TypedDict

`TypedDict` mendefinisikan bentuk dict dengan key yang tetap.

```python
from typing import TypedDict


class Siswa(TypedDict):
    nama: str
    umur: int
    aktif: bool


def tampilkan(siswa: Siswa) -> str:
    return f"{siswa['nama']} ({siswa['umur']} tahun)"


andi: Siswa = {"nama": "Andi", "umur": 20, "aktif": True}
```

Saat berjalan, `Siswa` tetap dict biasa. Pemeriksa tipe yang memastikan key dan nilainya benar.

## Anotasi pada Kelas dan Metode

```python
class Rekening:
    pemilik: str
    saldo: int

    def __init__(self, pemilik: str, saldo: int = 0) -> None:
        self.pemilik = pemilik
        self.saldo = saldo

    def setor(self, jumlah: int) -> int:
        self.saldo += jumlah
        return self.saldo
```

Aturan kecil:

* `__init__` selalu mengembalikan `None`. Tulis `-> None`.
* Parameter `self` dan `cls` tidak perlu diberi anotasi.
* Anotasi atribut ditulis di badan kelas, bukan di dalam `__init__`.

## Struktur Bersarang

Anotasi bisa ditumpuk.

```python
def kelompokkan(data: list[dict[str, int]]) -> dict[str, list[int]]:
    hasil: dict[str, list[int]] = {}
    for item in data:
        for kunci, nilai in item.items():
            hasil.setdefault(kunci, []).append(nilai)
    return hasil
```

Bacalah dari dalam ke luar: list berisi dict, dan hasilnya dict berisi list.

## Membaca Anotasi Saat Runtime

Anotasi disimpan di atribut `__annotations__`.

```python
def contoh(a: int, b: str = "x", c: list[int] | None = None) -> bool:
    return True


print(contoh.__annotations__)
# {'a': <class 'int'>, 'b': <class 'str'>, 'c': list[int] | None, 'return': <class 'bool'>}
```

| Cara | Hasil |
| --- | --- |
| `func.__annotations__` | dict anotasi mentah |
| `inspect.signature(func)` | tampilan tanda tangan fungsi |
| `typing.get_type_hints(func)` | anotasi yang sudah diselesaikan |

`get_type_hints` lebih aman untuk anotasi yang memakai nama dari modul lain.

## Memeriksa dengan mypy

Python tidak memeriksa tipe. Jalankan alat terpisah.

```bash
pip install mypy
mypy src/00Basic/16typeannotations.py
```

Contoh kesalahan yang ditangkap mypy:

```text
error: Argument 1 to "tambah" has incompatible type "str"; expected "int"
```

Pasang juga `pyright` atau ekstensi Python di editor agar kesalahan terlihat saat menulis kode.

## Kapan Memakai Anotasi?

Pakai anotasi jika:

* Fungsi dipakai orang lain atau dipakai di banyak file.
* Proyek lebih dari beberapa ratus baris.
* Data berbentuk dict atau list bersarang yang mudah salah.
* Ingin bantuan *autocomplete* dan pemeriksaan di editor.

Tidak wajib untuk skrip pendek sekali pakai.

## Kesalahan yang Sering Terjadi

* **Mengira anotasi mencegah error** → anotasi tidak dicek saat runtime.
* **`list` tanpa isi** → `list` saja berarti list apa pun. Tulis `list[int]` bila isinya jelas.
* **`Optional[int]` dianggap wajib** → artinya `int` atau `None`, tetap boleh `None`.
* **`None` ditulis sebagai tipe** → tulis `None` hanya untuk nilai balik. Untuk tipe, pakai `None` di dalam `| None`.
* **Parameter default `None` tanpa `| None`** → `def f(x: int = None)` salah. Tulis `int | None = None`.
* **`tuple[int]` untuk banyak nilai** → itu berarti tepat satu int. Untuk jumlah bebas, pakai `tuple[int, ...]`.
* **`__init__` tanpa `-> None`** → pemeriksa tipe akan mengeluh.
* **Terlalu banyak `Any`** → anotasi kehilangan manfaatnya.
* **Memakai `List`, `Dict`, `Tuple` dari `typing`** → bentuk huruf kecil lebih modern.
* **Menganggap TypedDict membuat kelas** → saat runtime tetap dict biasa.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
