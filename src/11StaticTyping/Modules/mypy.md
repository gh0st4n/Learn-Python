# mypy

**mypy** adalah **static type checker** untuk Python. mypy membaca anotasi tipe di kode, lalu melaporkan ketidakcocokan **sebelum** program dijalankan.

mypy tidak mengubah cara Python bekerja. Program tetap jalan seperti biasa; mypy hanya memberi laporan error tipe.

Contoh kode pendamping ada di [mypy.py](./mypy.py). Daftar isi Static Typing ada di [00INDEX.md](../00INDEX.md).

## Kenapa mypy?

| Tanpa mypy | Dengan mypy |
| --- | --- |
| Error tipe baru ketahuan saat runtime | Ketahuan sebelum deploy |
| Refactor takut merusak | Perubahan besar lebih aman |
| Editor hanya tahu sebagian | Autocomplete dan cek lebih akurat |
| Dokumentasi tipe hanya catatan | Tipe ikut diperiksa |

## Instalasi

```bash
pip install mypy

# cek versi
mypy --version
```

Disarankan memasang mypy di virtualenv proyek atau sebagai paket dev (`pip install --dev`/`pipenv install --dev mypy`).

## Menjalankan mypy

```bash
# satu file
mypy app.py

# satu folder
mypy src

# file tertentu dengan konfigurasi ketat
mypy --strict app.py
```

Contoh:

```python
def kali(a: int, b: int) -> int:
    return a * b


hasil: int = kali(1, "2")
```

Keluaran `mypy`:

```text
contoh.py:5: error: Argument 2 to "kali" has incompatible type "str"; expected "int"
Found 1 error in 1 file
```

Python sendiri tetap menjalankan kode itu. Dengan `kali(1, "2")`, hasilnya string `"12"`, bukan `2`.

## Anotasi yang Diperiksa

### Fungsi

```python
def salam(nama: str) -> str:
    return f"Halo, {nama}!"


def cetak(items: list[str]) -> None:
    for item in items:
        print(item)
```

### Variabel

```python
umur: int = 25
nama: str = "Andi"
umur_salah: int = "25"      # mypy: Incompatible types in assignment
```

### Optional dan narrowing

```python
def cari_user(user_id: int) -> str | None:
    if user_id == 1:
        return "Andi"
    return None


nama = cari_user(1)
if nama is not None:        # narrowing: di sini mypy tahu nama adalah str
    print(nama.upper())
```

Tanpa pengecekan `is not None`, `nama.upper()` dilaporkan error.

### Koleksi

```python
angka: list[int] = [1, 2, 3]
nilai: dict[str, int] = {"Andi": 90}
unik: set[str] = {"a", "b"}
pasangan: tuple[int, str] = (1, "satu")
banyak: tuple[int, ...] = (1, 2, 3)
```

### TypedDict

```python
from typing import TypedDict


class User(TypedDict):
    nama: str
    umur: int


user: User = {"nama": "Andi", "umur": 25}
```

Kunci yang salah atau tipe nilai yang salah akan dilaporkan.

### dataclass

```python
from dataclasses import dataclass


@dataclass
class Titik:
    x: float
    y: float
    label: str = "titik"


p = Titik(1.0, 2.0)
```

Atribut class ikut diperiksa tipenya.

### Protocol

```python
from typing import Protocol


class BisaBicara(Protocol):
    def bicara(self) -> str: ...


def sapa(hewan: BisaBicara) -> str:
    return hewan.bicara()


class Kucing:
    def bicara(self) -> str:
        return "Meong"


print(sapa(Kucing()))
```

`Protocol` membuat *duck typing* yang tetap dicek mypy. Tidak perlu pewarisan.

### Callable

```python
from typing import Callable


def terapkan(f: Callable[[int], int], nilai: int) -> int:
    return f(nilai)


print(terapkan(lambda n: n * n, 5))      # 25
```

## Konfigurasi mypy

Pengaturan bisa ditaruh di `pyproject.toml`:

```toml
[tool.mypy]
python_version = "3.12"
strict = true
warn_unused_ignores = true
warn_return_any = true
disallow_untyped_defs = true
```

Atau di `mypy.ini` / `.mypy.ini`:

```ini
[mypy]
python_version = 3.12
strict = True
```

| Opsi | Fungsi |
| --- | --- |
| `strict = true` | Mengaktifkan semua pemeriksaan ketat |
| `disallow_untyped_defs` | Fungsi tanpa anotasi dianggap error |
| `warn_unused_ignores` | `# type: ignore` yang tidak perlu dilaporkan |
| `warn_return_any` | Fungsi yang mengembalikan `Any` diberi peringatan |
| `ignore_missing_imports` | Library tanpa tipe tidak dianggap error |
| `exclude` | Folder yang tidak diperiksa |

Contoh mengecualikan folder:

```toml
[tool.mypy]
exclude = ["migrations/", "build/"]
```

## Pemeriksaan per Modul

Untuk repo lama, aktifkan mypy bertahap:

```toml
[tool.mypy]
python_version = "3.12"

[[tool.mypy.overrides]]
module = "app.lama.*"
ignore_errors = true
```

Atau jalankan per folder:

```bash
mypy src/baru
mypy src/lama
```

## type: ignore

Kadang kode pihak ketiga tidak punya tipe. Gunakan `# type: ignore` seperlunya:

```python
try:
    hasil = library_tanpa_tipe.fungsi()      # type: ignore[attr-defined]
except NameError:
    hasil = "library belum terpasang"
print(hasil)
```

Lebih baik sebut kode error-nya (`[arg-type]`, `[attr-defined]`, `[import-untyped]`) daripada `ignore` polos.

## mypy di CI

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

Dengan begitu, pull request yang merusak tipe tidak bisa digabung.

## mypy vs. Alat Lain

| Alat | Kelebihan | Kekurangan |
| --- | --- | --- |
| **mypy** | Paling umum, banyak dokumentasi | Relatif lebih lambat |
| `pyright` | Cepat, terintegrasi VS Code | Ditulis dalam TypeScript |
| `pyre` | Cepat untuk codebase besar | Setup lebih rumit |
| `ty` | Baru, sangat cepat | Masih berkembang |

Semua alat membaca anotasi tipe yang sama.

## Kesalahan yang Sering Terjadi

* **Mengira mypy membuat program lebih cepat** → mypy tidak mengubah runtime. Manfaatnya untuk menemukan bug lebih awal.
* **Menjalankan mypy tanpa target** → jalankan `mypy app.py` atau `mypy src`.
* **Memasang `strict = true` langsung di repo lama** → ratusan error. Aktifkan per modul.
* **Menandai semua error dengan `# type: ignore`** → error penting ikut tersembunyi. Perbaiki dulu.
* **Memakai `Any` di mana-mana** → pemeriksaan tipe mati untuk nilai itu.
* **Mengira anotasi membuat validasi runtime** → gunakan Pydantic jika butuh validasi saat runtime.
* **Library pihak ketiga tanpa tipe** → mypy melaporkan `Cannot find implementation or library stub`. Tambahkan `ignore_missing_imports = true` atau pakai *stub* `types-*`.
* **Lupa `from __future__ import annotations`** → tipe yang merujuk class sendiri gagal di Python lama.
* **Menamai file proyek `typing.py`** → menutupi modul bawaan `typing` dan membuat impor gagal. Ganti nama file.
* **Mypy tidak menemukan konfigurasi** → jalankan dari root proyek yang berisi `pyproject.toml`/`mypy.ini`, atau beri `--config-file`.
* **`--strict` melaporkan fungsi tanpa anotasi** → tambahkan anotasi parameter dan return.

## Ringkasan

| Konsep | Intinya |
| --- | --- |
| `mypy app.py` | Periksa tipe satu file |
| `mypy --strict app.py` | Periksa ketat |
| `pyproject.toml` | Konfigurasi mypy |
| `# type: ignore[kode]` | Abaikan error tertentu |
| `Optional`/`T \| None` | Nilai bisa `None`, cek sebelum dipakai |
| `Protocol` | Duck typing yang diperiksa |
| CI | Jalankan mypy di pipeline |

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
