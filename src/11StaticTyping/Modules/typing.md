# typing

**typing** adalah modul bawaan Python untuk menulis **anotasi tipe**. Modul ini menyediakan tipe-tipe yang tidak cukup ditulis dengan tipe bawaan seperti `int`, `str`, atau `list`.

Anotasi tipe dari `typing` tidak mengubah cara Python menjalankan program. Fungsinya memberi petunjuk ke manusia, editor, dan static type checker seperti `mypy`, `pyright`, atau `pyre`.

Contoh kode pendamping ada di [typing.py](./typing.py). Daftar isi Static Typing ada di [00INDEX.md](../00INDEX.md).

> Sejak Python 3.9 dan 3.10, banyak tipe dari `typing` bisa ditulis langsung: `list[int]`, `dict[str, int]`, `int | str`, `str | None`. Modul `typing` tetap dipakai untuk `Any`, `Callable`, `Protocol`, `TypedDict`, `Literal`, `TypeVar`, dan lainnya.

## Isi Modul typing

| Tipe | Fungsi | Alternatif modern |
| --- | --- | --- |
| `Any` | Tipe bebas, mematikan pemeriksaan | - |
| `Union[A, B]` | `A` atau `B` | `A \| B` (3.10+) |
| `Optional[T]` | `T` atau `None` | `T \| None` (3.10+) |
| `Callable[[A], B]` | Tipe fungsi | - |
| `TypeVar` | Tipe generik | - |
| `Generic[T]` | Class generik | - |
| `Protocol` | Duck typing terstruktur | - |
| `TypedDict` | `dict` dengan kunci tetap | - |
| `Literal[...]` | Nilai dari pilihan tertentu | - |
| `Final` | Nilai tidak boleh diubah | - |
| `ClassVar` | Variabel milik class | - |
| `Annotated[T, meta]` | Tipe + metadata | - |
| `TypeAlias` | Alias tipe eksplisit | `type X = ...` (3.12+) |
| `List`, `Dict`, `Set`, `Tuple` | Versi lama `list`, `dict`, dll. | `list[...]` sejak 3.9 |

## Any

`Any` berarti "tipe apa saja". Static checker tidak memeriksa nilai bertipe `Any`.

```python
from typing import Any


def bebas(data: Any) -> Any:
    return data


print(bebas(123))
print(bebas("teks"))
print(bebas([1, 2, 3]))
```

Gunakan `Any` hanya jika tipe benar-benar tidak diketahui. Terlalu banyak `Any` membuat pemeriksaan tipe tidak berguna.

## Union dan Optional

```python
from typing import Optional, Union


def konversi(nilai: Union[int, str]) -> str:
    return str(nilai)


def cari(uid: int) -> Optional[str]:
    return "Andi" if uid == 1 else None


print(konversi(10))       # 10
print(cari(1))            # Andi
print(cari(2))            # None
```

Penulisan modern:

```python
def konversi(nilai: int | str) -> str:
    return str(nilai)


def cari(uid: int) -> str | None:
    return "Andi" if uid == 1 else None


print(konversi("abc"))
print(cari(2))
```

## Callable

`Callable[[tipe_arg1, tipe_arg2], tipe_return]` menunjukkan tipe fungsi.

```python
from typing import Callable


def terapkan(f: Callable[[int], int], nilai: int) -> int:
    return f(nilai)


def tambah_1(n: int) -> int:
    return n + 1


print(terapkan(tambah_1, 5))          # 6
print(terapkan(lambda n: n * n, 5))   # 25
```

`Callable[..., int]` berarti fungsi dengan argumen apa saja dan mengembalikan `int`.

## TypeVar dan Generic

`TypeVar` membuat tipe generik: fungsi atau class yang bekerja untuk banyak tipe sambil mempertahankan hubungan antar tipe.

```python
from typing import TypeVar


T = TypeVar("T")


def tukar(a: T, b: T) -> tuple[T, T]:
    return b, a


print(tukar(1, 2))          # (2, 1)
print(tukar("a", "b"))      # ('b', 'a')
```

```python
from typing import Generic, TypeVar


T = TypeVar("T")


class Kotak(Generic[T]):
    def __init__(self, isi: T):
        self.isi = isi

    def ambil(self) -> T:
        return self.isi


k = Kotak[int](42)
print(k.ambil())            # 42
```

`TypeVar("T")` bisa dibatasi: `TypeVar("T", int, float)` atau `TypeVar("T", bound=Animal)`.

## Protocol

`Protocol` mendefinisikan "bentuk" yang harus dimiliki sebuah objek tanpa perlu pewarisan (*duck typing*).

```python
from typing import Protocol


class BisaBicara(Protocol):
    def bicara(self) -> str: ...


class Kucing:
    def bicara(self) -> str:
        return "Meong"


def sapa(hewan: BisaBicara) -> str:
    return hewan.bicara()


print(sapa(Kucing()))       # Meong
```

`Kucing` tidak mewarisi `BisaBicara`, tetapi punya method `bicara`, jadi dianggap cocok.

## TypedDict

`TypedDict` memberi tipe pada `dict` dengan kunci tertentu.

```python
from typing import TypedDict


class User(TypedDict):
    nama: str
    umur: int


user: User = {"nama": "Andi", "umur": 25}
print(user)
```

Sejak Python 3.11 ada `NotRequired` dan `Required` untuk menandai kunci opsional atau wajib.

## Literal

`Literal` membatasi nilai ke beberapa pilihan.

```python
from typing import Literal


Mode = Literal["cepat", "lambat"]


def pilih_mode(mode: Mode) -> str:
    return f"mode {mode}"


print(pilih_mode("cepat"))
```

## Final dan ClassVar

```python
from typing import ClassVar, Final


batas: Final[int] = 10          # tidak boleh diubah setelah ditetapkan


class Konfigurasi:
    jumlah: ClassVar[int] = 3   # milik class, bukan instance

    def __init__(self, nama: str):
        self.nama = nama


k = Konfigurasi("utama")
print(k.nama, Konfigurasi.jumlah)
```

`Final` dan `ClassVar` adalah aturan untuk static checker. Python tetap menjalankannya seperti biasa.

## Annotated

`Annotated` menempelkan metadata pada tipe. Metadata tidak mengubah tipe, tetapi bisa dibaca library lain (misalnya Pydantic atau FastAPI).

```python
from typing import Annotated

Umur = Annotated[int, "rentang 0-150"]
umur: Umur = 25
print(umur)
```

## Alias Tipe

```python
from typing import TypeAlias

Koordinat: TypeAlias = tuple[float, float]


def tengah(a: Koordinat, b: Koordinat) -> Koordinat:
    return ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)


print(tengah((0.0, 0.0), (2.0, 4.0)))
```

Di Python 3.12 ke atas ada sintaks baru:

```python
type Koordinat = tuple[float, float]


def tengah(a: Koordinat, b: Koordinat) -> Koordinat:
    return ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)


print(tengah((0.0, 0.0), (2.0, 4.0)))
```

## from __future__ import annotations

Baris ini membuat anotasi disimpan sebagai teks dan tidak dievaluasi saat runtime. Berguna untuk tipe yang merujuk class sendiri atau tipe yang belum bisa dipakai di versi Python lama.

```python
from __future__ import annotations


class Node:
    def __init__(self, nilai: int, berikut: Node | None = None):
        self.nilai = nilai
        self.berikut = berikut


print(Node(1).nilai)
```

## Introspeksi Anotasi

Anotasi bisa dibaca saat runtime dengan `get_type_hints()`, `get_origin()`, dan `get_args()`.

```python
from typing import get_args, get_origin, get_type_hints


def fungsi(umur: int, nama: str | None = None) -> bool:
    return umur > 0


print(get_type_hints(fungsi))
print(get_origin(list[int]))    # <class 'list'>
print(get_args(list[int]))      # (<class 'int'>,)
```

Library seperti Pydantic memakai teknik ini untuk validasi.

## typing vs. Anotasi Modern

| Tulis ini (lama) | Lebih ringkas (modern) | Sejak Python |
| --- | --- | --- |
| `List[int]` | `list[int]` | 3.9 |
| `Dict[str, int]` | `dict[str, int]` | 3.9 |
| `Tuple[int, str]` | `tuple[int, str]` | 3.9 |
| `Set[str]` | `set[str]` | 3.9 |
| `Union[int, str]` | `int \| str` | 3.10 |
| `Optional[str]` | `str \| None` | 3.10 |
| `TypeAlias` | `type X = ...` | 3.12 |

Gunakan bentuk modern jika proyek memakai Python versi baru. Bentuk lama tetap diperlukan untuk kompatibilitas.

## Kesalahan yang Sering Terjadi

* **Menamai file proyek `typing.py`** → menutupi modul bawaan `typing`. Saat skrip lain menjalankan `from typing import ...`, yang terimpor adalah file proyek, bukan modul Python. Ganti nama file atau hapus folder skrip dari `sys.path`.
* **Mengira anotasi dicek saat runtime** → Python tidak memeriksa tipe. Butuh `mypy`/`pyright`/`pyre` atau Pydantic.
* **Memakai `Any` di semua tempat** → pemeriksaan tipe tidak berguna.
* **`Optional[str]` lalu langsung memanggil `.upper()`** → checker mengingatkan, kode bisa error saat `None`. Cek `is not None`.
* **`List[int]` di Python 3.8** → `TypeError: 'type' object is not subscriptable`. Pakai `from typing import List` atau versi Python lebih baru.
* **`list[int]` pada versi Python lama tanpa `from __future__ import annotations`** → anotasi gagal dievaluasi.
* **Lupa `return` di dalam body `Protocol`** → jangan pakai `pass` di method Protocol yang bertipe; pakai `...` dan anotasi `-> str`.
* **`TypeVar` dengan nama sama di dua tempat** → membingungkan checker. Beri nama unik seperti `T`, `U`, atau `TItem`.
* **Mengira `Final` dicek saat runtime** → Python tetap mengizinkan perubahan; hanya static checker yang melarang.
* **Mengira `TypedDict` membuat validasi** → `TypedDict` hanya tipe untuk checker. Untuk validasi runtime, pakai Pydantic.
* **`from __future__ import annotations` diletakkan setelah kode** → harus di baris pertama file (setelah docstring).

## Ringkasan

| Tipe | Kegunaan singkat |
| --- | --- |
| `Any` | Tipe bebas |
| `Union` / `Optional` | Pilihan tipe / boleh `None` |
| `Callable` | Tipe fungsi |
| `TypeVar` / `Generic` | Tipe generik |
| `Protocol` | Duck typing terstruktur |
| `TypedDict` | `dict` berkunci tetap |
| `Literal` | Nilai dari pilihan tertentu |
| `Final` / `ClassVar` | Aturan variabel |
| `Annotated` | Tipe + metadata |
| `TypeAlias` | Alias tipe |
| `get_type_hints` | Baca anotasi saat runtime |

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
