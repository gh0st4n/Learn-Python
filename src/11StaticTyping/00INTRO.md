# Static Typing

**Static typing** adalah praktik memberi **anotasi tipe** pada kode Python, lalu memeriksanya dengan alat seperti `mypy`, `pyright`, atau `pyre` **sebelum** program dijalankan. Tujuannya menangkap bug seperti salah tipe, argumen kurang, atau atribut yang tidak ada lebih awal.

Python tetap bahasa **dinamis**. Anotasi tipe tidak mengubah cara Python menjalankan program. Pemeriksaan dilakukan oleh alat terpisah (static type checker).

Materi ini bagian dari [Static Typing](./00INDEX.md). Daftar isi utama ada di [00INDEX.md](./00INDEX.md).

## Dynamic vs. Static Typing

| Aspek | Dynamic (tanpa anotasi) | Static (dengan anotasi + checker) |
| --- | --- | --- |
| Kapan tipe dicek | Saat program jalan | Sebelum program jalan |
| Contoh error | `TypeError` saat runtime | Ditemukan di editor/CI |
| Kode | Lebih singkat | Lebih jelas |
| Alat | - | `mypy`, `pyright`, `pyre` |
| Di runtime | - | Tidak ada pemeriksaan otomatis* |

\* Kecuali library seperti **Pydantic** yang memvalidasi data saat runtime.

Contoh masalah yang ditangkap static typing:

```python
def salam(nama: str) -> str:
    return f"Halo {nama}"


salam(123)      # Python tetap jalan... walau tipenya salah
```

Dengan `mypy`, baris `salam(123)` langsung dilaporkan sebagai error **sebelum** dijalankan.

## Anotasi Tipe Dasar

```python
nama: str = "Andi"
umur: int = 25
tinggi: float = 170.5
aktif: bool = True
hobi: list[str] = ["baca", "koding"]
nilai: dict[str, int] = {"matematika": 90}
koordinat: tuple[int, int] = (10, 20)
```

Python tidak memaksa tipe saat runtime. Anotasi hanya petunjuk untuk manusia dan alat.

```python
x: int = "bukan angka"   # Python jalankan biasa, mypy melaporkan error
```

## Anotasi Fungsi

```python
def luas_persegi_panjang(panjang: float, lebar: float) -> float:
    return panjang * lebar


def cetak_semua(items: list[str]) -> None:
    for item in items:
        print(item)


luas_persegi_panjang(4, 5)          # OK
luas_persegi_panjang("4", 5)        # mypy: argumen pertama harus float
```

| Bagian | Arti |
| --- | --- |
| `nama: str` | Parameter `nama` bertipe `str` |
| `-> float` | Fungsi mengembalikan `float` |
| `-> None` | Fungsi tidak mengembalikan nilai |
| Tanpa `->` | Checker mencoba menyimpulkan tipe |

## Koleksi dan Tipe Bawaan

```python
angka: list[int] = [1, 2, 3]
nama_unik: set[str] = {"Andi", "Budi"}
pasangan: dict[str, float] = {"a": 1.0}
tetap: tuple[int, str, bool] = (1, "dua", True)
banyak: tuple[int, ...] = (1, 2, 3, 4)     # tuple berisi int sejumlah apa pun
```

Sejak Python 3.9, `list[int]` bisa langsung dipakai. Di Python 3.8 dan lebih lama, pakai `from typing import List` lalu `List[int]`.

Untuk Python 3.9 ke atas, `from __future__ import annotations` di baris pertama file membuat anotasi tidak dievaluasi saat runtime. Ini berguna untuk tipe yang merujuk dirinya sendiri.

## Optional, Union, dan Any

```python
from typing import Optional, Union, Any


def cari_user(id: int) -> Optional[str]:
    if id == 1:
        return "Andi"
    return None


def konversi(nilai: Union[int, str]) -> str:
    return str(nilai)


def bebas(data: Any) -> Any:
    return data
```

| Tipe | Artinya | Penulisan modern (3.10+) |
| --- | --- | --- |
| `Optional[T]` | `T` atau `None` | `T \| None` |
| `Union[A, B]` | `A` atau `B` | `A \| B` |
| `Any` | Tipe apa saja | `Any` |
| `Callable[[int], str]` | Fungsi `int -> str` | sama |

```python
def cari_user(id: int) -> str | None:
    return "Andi" if id == 1 else None
```

## TypedDict dan dataclass

`TypedDict` memberi tipe pada `dict` dengan kunci tetap.

```python
from typing import TypedDict


class User(TypedDict):
    nama: str
    umur: int


user: User = {"nama": "Andi", "umur": 25}
```

`dataclass` menggabungkan data dan tipe dalam satu class.

```python
from dataclasses import dataclass


@dataclass
class Titik:
    x: float
    y: float
    label: str = "titik"


p = Titik(1.0, 2.0)
print(p)
print(p.label)
```

Atribut `x`, `y`, dan `label` punya tipe yang bisa diperiksa checker.

## Alat Pemeriksa Tipe

| Alat | Pembuat | Catatan |
| --- | --- | --- |
| `mypy` | Proyek mypy | Paling umum, banyak dipakai |
| `pyright` | Microsoft | Cepat, dipakai VS Code (Pylance) |
| `pyre` | Meta | Cepat untuk codebase besar |
| `ty` | Astral | Checker baru berbasis Rust |

Contoh menjalankan `mypy`:

```bash
pip install mypy
mypy app.py
```

Contoh `app.py` yang punya error tipe:

```python
def tambah(a: int, b: int) -> int:
    return a + b


print(tambah("1", "2"))    # Python jalan (hasil "12"), tapi ini salah tipe
```

Keluaran `mypy` kira-kira:

```text
app.py:5: error: Argument 1 to "tambah" has incompatible type "str"; expected "int"
Found 1 error in 1 file
```

Konfigurasi `mypy` bisa ditaruh di `pyproject.toml`:

```toml
[tool.mypy]
python_version = "3.12"
strict = true
warn_unused_ignores = true
```

Di VS Code, `pyright` (lewat Pylance) langsung memberi garis bawah merah tanpa menjalankan perintah.

## Pydantic: Validasi Saat Runtime

Anotasi tipe biasanya tidak dicek saat program jalan. **Pydantic** memakai anotasi itu untuk memvalidasi dan mengubah tipe data saat runtime.

```python
try:
    from pydantic import BaseModel

    class User(BaseModel):
        nama: str
        umur: int

    u = User(nama="Andi", umur="25")   # "25" diubah jadi 25
    print(u)
except ImportError:
    print("Pydantic belum terpasang. Jalankan: pip install pydantic")
```

Pydantic sering dipakai bersama FastAPI untuk validasi request. Jika `pydantic` belum terpasang: `pip install pydantic`.

## Type Checking di CI

Tambahkan pemeriksaan tipe ke pipeline agar error ketahuan sebelum merge:

```yaml
# .github/workflows/typecheck.yml
name: typecheck
on: [push, pull_request]
jobs:
  mypy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: pip install mypy
      - run: mypy src
```

Mulai dari file baru atau modul penting. Tidak perlu langsung `strict` untuk seluruh repo lama.

## Kapan Pakai Static Typing?

| Kebutuhan | Saran |
| --- | --- |
| Skrip kecil sekali pakai | Anotasi seadanya, checker opsional |
| Proyek tim | Anotasi + `mypy`/`pyright` di CI |
| Library publik | Anotasi lengkap, penting untuk pengguna |
| Validasi data dari luar (API/form) | Pydantic |
| Codebase besar | `pyright`/`pyre`, bertahap per modul |

## Kesalahan yang Sering Terjadi

* **Mengira anotasi dicek saat runtime** → Python tidak memeriksa tipe. Perlu `mypy`/`pyright` atau Pydantic.
* **Menjalankan `mypy` tanpa target** → mypy bingung. Beri nama file/folder: `mypy app.py` atau `mypy src`.
* **Menganggap `Any` aman** → `Any` mematikan pemeriksaan untuk nilai itu. Pakai seperlunya.
* **`list[int]` di Python 3.8** → error `TypeError: 'type' object is not subscriptable`. Pakai `List[int]` dari `typing` atau upgrade Python.
* **Lupa `from __future__ import annotations`** → tipe yang merujuk class sendiri gagal dievaluasi.
* **Anotasi `Optional[str]` tapi lupa cek `None`** → checker mengizinkan `None`, tapi kode Anda memanggil `.upper()` padanya.
* **Memasang `# type: ignore` di semua error** → error tersembunyi. Perbaiki dulu, baru abaikan yang benar-benar perlu.
* **Menambah `strict = true` langsung di repo lama** → ratusan error sekaligus. Aktifkan per modul.
* **Mengira `mypy` mempercepat program** → anotasi tidak mempercepat eksekusi. Manfaatnya untuk deteksi bug dan keterbacaan.
* **Memakai Pydantic tanpa memasangnya** → `ModuleNotFoundError`. Pasang dengan `pip install pydantic`.

## Materi Berikutnya

Materi lanjutan di folder `Modules/`:

* `typing.md` — modul `typing` bawaan Python.
* `mypy.md` — static type checker.
* `pyright.md` — type checker dari Microsoft.
* `pyre.md` — type checker dari Meta.
* `Pydantic.md` — validasi data saat runtime.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
