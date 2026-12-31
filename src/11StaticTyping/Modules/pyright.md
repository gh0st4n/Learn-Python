# pyright

**Pyright** adalah **static type checker** untuk Python buatan **Microsoft**. Pyright ditulis dalam **TypeScript** dan membaca anotasi tipe di kode Python sebelum program dijalankan.

Pyright juga berperan sebagai **language server**: ia berkomunikasi dengan editor lewat **LSP** (*Language Server Protocol*) untuk memberi autocomplete, tanda error, dan definisi. Di VS Code, Pyright dipakai lewat ekstensi **Pylance**.

Contoh kode pendamping ada di [pyright.py](./pyright.py). Daftar isi Static Typing ada di [00INDEX.md](../00INDEX.md).

## Kenapa Pyright?

| Aspek | Pyright |
| --- | --- |
| Kecepatan | Cepat, cocok untuk editor |
| Bahasa implementasi | TypeScript (Node.js) |
| Mode ketat | `basic`, `standard`, `strict`, `all`, `off` |
| Konfigurasi | `pyrightconfig.json` atau `pyproject.toml` |
| Integrasi editor | VS Code lewat Pylance |
| Alternatif komunitas | `basedpyright` |

Pyright membaca anotasi tipe yang sama dengan `mypy` dan `pyre`, jadi kode yang lolos di satu checker umumnya juga lolos di checker lain.

## Instalasi

```bash
# lewat npm (butuh Node.js)
npm install -g pyright

# atau lewat pip (membutuhkan Node.js di dalamnya)
pip install pyright

# cek versi
pyright --version
```

Di VS Code, ekstensi **Python** dengan **Pylance** sudah membawa Pyright; Anda tidak perlu memasang apa pun untuk melihat error di editor.

## Menjalankan Pyright

```bash
# satu file
pyright app.py

# satu folder
pyright src

# mode ketat dari CLI
pyright --level error app.py

# memakai konfigurasi tertentu
pyright --project pyrightconfig.json
```

Contoh kode yang punya error tipe:

```python
def kali(a: int, b: int) -> int:
    return a * b


hasil: int = kali(1, "2")
```

Keluaran `pyright` kira-kira:

```text
contoh.py
  contoh.py:5:20 - error: Argument of type "Literal['2']" cannot be assigned to parameter "b" of type "int" in function "kali"
  1 error, 0 warnings, 0 informations
```

Teks persisnya bisa berbeda tergantung versi. Yang penting, Pyright menunjuk file, baris, dan tipe yang salah.

## Konfigurasi `pyrightconfig.json`

```json
{
  "include": ["src"],
  "exclude": ["**/__pycache__", "build"],
  "typeCheckingMode": "standard",
  "pythonVersion": "3.12",
  "reportMissingImports": "error",
  "reportUnusedImport": "warning"
}
```

| Kunci | Fungsi |
| --- | --- |
| `include` | Folder/file yang diperiksa |
| `exclude` | Folder/file yang dilewati |
| `typeCheckingMode` | `off`, `basic`, `standard`, `strict`, `all` |
| `pythonVersion` | Versi Python yang jadi acuan |
| `venvPath` / `venv` | Menunjuk virtualenv proyek |
| `reportMissingImports` | Tingkat laporan untuk impor yang tidak ditemukan |
| `reportUnusedImport` | Tingkat laporan untuk impor tidak terpakai |

Pyright juga bisa membaca konfigurasi dari `pyproject.toml`:

```toml
[tool.pyright]
include = ["src"]
exclude = ["**/__pycache__", "build"]
typeCheckingMode = "standard"
pythonVersion = "3.12"
```

## Mode Pemeriksaan

| Mode | Isi |
| --- | --- |
| `off` | Tidak memeriksa tipe |
| `basic` | Pemeriksaan dasar, cocok untuk mulai |
| `standard` | Seimbang (bawaan Pyright) |
| `strict` | Ketat, hampir semua tipe harus jelas |
| `all` | Semua aturan aktif, sangat ketat |

```json
{
  "typeCheckingMode": "strict"
}
```

Untuk repo lama, mulai dari `basic` lalu naik ke `standard`, kemudian `strict` per folder.

## Anotasi Dasar

```python
def tambah(a: int, b: int) -> int:
    return a + b


nama: str = "Andi"
umur: int = 25
tinggi: float = 170.5
aktif: bool = True
```

Koleksi:

```python
angka: list[int] = [1, 2, 3]
nilai: dict[str, int] = {"Andi": 90}
unik: set[str] = {"a", "b"}
pasangan: tuple[int, str] = (1, "satu")
banyak: tuple[int, ...] = (1, 2, 3)
```

## Optional dan Narrowing

```python
def cari_user(user_id: int) -> str | None:
    if user_id == 1:
        return "Andi"
    return None


nama = cari_user(1)
if nama is not None:
    print(nama.upper())      # di sini nama pasti str
```

Pyright memahami pengecekan `is not None`, `isinstance`, `hasattr`, dan `if not ...: return` sebagai *narrowing*.

## TypedDict, dataclass, Protocol

```python
from dataclasses import dataclass
from typing import Protocol, TypedDict


class User(TypedDict):
    nama: str
    umur: int


@dataclass
class Titik:
    x: float
    y: float


class BisaBicara(Protocol):
    def bicara(self) -> str: ...


class Kucing:
    def bicara(self) -> str:
        return "Meong"


def sapa(hewan: BisaBicara) -> str:
    return hewan.bicara()


print(sapa(Kucing()))
```

## Literal

`Literal` membatasi nilai ke pilihan tertentu.

```python
from typing import Literal


def pilih_mode(mode: Literal["cepat", "lambat"]) -> str:
    return f"mode {mode}"


print(pilih_mode("cepat"))
```

Memanggil `pilih_mode("lain")` akan dilaporkan Pyright sebagai error.

## Mengabaikan Error

```python
def kali(a: int, b: int) -> int:
    return a * b


hasil = kali(1, "2")      # type: ignore
print(hasil)              # 2
```

| Bentuk | Arti |
| --- | --- |
| `# type: ignore` | Abaikan semua error di baris itu |
| `# type: ignore[arg-type]` | Abaikan jenis error tertentu (bentuk lebih aman) |
| `# pyright: ignore[kode]` | Bentuk khusus Pyright |
| `# pyright: basic` / `strict` / `off` | Ubah mode untuk file itu |

`# pyright: strict` di baris atas file membuat file itu diperiksa ketat tanpa mengubah konfigurasi proyek.

## Stub dan Library Tanpa Tipe

Jika library pihak ketiga tidak punya anotasi tipe, Pyright melaporkan `reportMissingTypeStubs` atau `reportUnknownMemberType`. Pilihannya:

1. Pasang *stub* dari `typeshed` atau paket `types-*`:
   ```bash
   pip install types-requests
   ```
2. Tambahkan `# pyright: ignore[reportMissingTypeStubs]` di impor.
3. Turunkan aturan di `pyrightconfig.json`:
   ```json
   {
     "reportMissingTypeStubs": "none"
   }
   ```

## Pyright di CI

```yaml
# .github/workflows/typecheck.yml
name: typecheck
on: [push, pull_request]
jobs:
  pyright:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: pip install pyright
      - run: pyright
```

Tanpa argumen, Pyright mencari `pyrightconfig.json` atau bagian `[tool.pyright]` di `pyproject.toml` dan memeriksa seluruh proyek.

## basedpyright

**basedpyright** adalah *fork* Pyright oleh komunitas. Isinya Pyright ditambah aturan yang lebih ketat (misalnya `reportAny`, `reportExplicitAny`) dan dukungan komunitas yang lebih terbuka.

```bash
pip install basedpyright
basedpyright app.py
```

Jika Anda memakai VS Code Pylance, konfigurasi `pyrightconfig.json` tetap kompatibel.

## Pyright vs. Alat Lain

| Alat | Kelebihan | Kekurangan |
| --- | --- | --- |
| `mypy` | Paling umum, dokumentasi banyak | Lebih lambat |
| **pyright** | Cepat, bawaan VS Code | Butuh Node.js / Python wrapper |
| `pyre` | Cepat untuk codebase Meta | Setup lebih rumit |
| `basedpyright` | Aturan lebih ketat | Bukan bawaan Pylance |

## Kesalahan yang Sering Terjadi

* **Mengira Pyright memvalidasi data runtime** → Pyright hanya alat static. Untuk data dari luar, pakai Pydantic.
* **`pyright: command not found`** → pasang dengan `npm install -g pyright` atau `pip install pyright`.
* **Pyright tidak menemukan package proyek** → arahkan `venvPath` dan `venv` di `pyrightconfig.json`.
* **Terlalu banyak error di awal** → mulai dari `typeCheckingMode: "basic"` lalu naik bertahap.
* **Mengandalkan `# type: ignore` tanpa kode** → error lain di baris itu ikut tersembunyi. Sebut kodenya jika bisa.
* **Mengira `basic` sama dengan `strict`** → `basic` jauh lebih longgar.
* **Konfigurasi ganda** → jangan taruh konfigurasi di `pyrightconfig.json` dan `pyproject.toml` sekaligus; Pyright memakai `pyrightconfig.json` lebih dulu.
* **`reportMissingImports` muncul padahal package terpasang** → interpreter yang dipakai berbeda. Set `venvPath`/`venv` atau `python.pythonPath` di editor.
* **Menamai file proyek `typing.py`** → menutupi modul bawaan `typing`. Ganti nama file.
* **Mengandalkan teks error yang sama persis dengan mypy** → pesan dan kode aturan Pyright berbeda.

## Ringkasan

| Konsep | Intinya |
| --- | --- |
| `pip install pyright` / `npm install -g pyright` | Pasang Pyright |
| `pyright app.py` | Periksa satu file |
| `pyright` | Periksa seluruh proyek sesuai konfigurasi |
| `pyrightconfig.json` | Konfigurasi proyek |
| `typeCheckingMode` | `off`, `basic`, `standard`, `strict`, `all` |
| `# type: ignore[kode]` | Abaikan error tertentu |
| Pylance | Ekstensi VS Code yang memakai Pyright |

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
