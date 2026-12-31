# Pyre

**Pyre** adalah **static type checker** untuk Python buatan Meta. Pyre memeriksa anotasi tipe di kode sebelum program dijalankan. Fokusnya kecepatan dan skala besar, sehingga dipakai di codebase besar milik Meta.

Pyre membaca anotasi tipe yang sama dengan `mypy`. Bedanya ada di cara kerja (daemon, query) dan komentar khusus seperti `# pyre-strict`.

Contoh kode pendamping ada di [pyre.py](./pyre.py). Daftar isi Static Typing ada di [00INDEX.md](../00INDEX.md).

> Meta sekarang juga mengembangkan **Pyrefly**, checker tipe baru berbasis Rust. Pyre tetap dipakai di banyak proyek, tetapi untuk proyek baru pertimbangkan `mypy`, `pyright`, atau `pyrefly`.

## Kenapa Pyre?

| Aspek | Pyre |
| --- | --- |
| Kecepatan | Didesain untuk codebase besar |
| Mode pemeriksaan | Per file (`unsafe`), `strict`, `declare` |
| Query tipe | `pyre query` untuk melihat tipe hasil inferensi |
| Taint analysis | Mendeteksi aliran data tidak aman |
| Komentar khusus | `# pyre-strict`, `# pyre-ignore`, `# pyre-fixme` |

## Instalasi

```bash
pip install pyre-check

# cek versi
pyre --version
```

Pyre membutuhkan Python 3.8+ dan di Linux/macOS memakai **watchman** untuk pemantauan file. Jika watchman tidak ada, Pyre tetap bisa jalan dengan mode lambat.

## Menjalankan Pyre

```bash
# buat konfigurasi di root proyek
pyre init

# jalankan pemeriksaan
pyre check

# lihat status daemon
pyre status

# hentikan daemon
pyre stop

# cari tipe dari suatu ekspresi
pyre query "reveal_type(x)"
```

`pyre init` membuat file `.pyre_configuration`:

```json
{
  "source_directories": ["src"],
  "search_path": ["."],
  "ignore_all_errors": ["build", "migrations"]
}
```

| Kunci | Fungsi |
| --- | --- |
| `source_directories` | Folder yang diperiksa |
| `search_path` | Folder sumber impor |
| `ignore_all_errors` | Folder yang tidak dilaporkan errornya |
| `site_package_search_strategy` | Cara mencari package pihak ketiga |
| `strict` | Mengaktifkan mode ketat secara global |

## Mode Pemeriksaan

Pyre menentukan seberapa ketat pemeriksaan per file lewat komentar di baris atas.

| Komentar | Arti |
| --- | --- |
| `# pyre-strict` | Mode ketat: semua fungsi wajib beranotasi |
| `# pyre-unsafe` | Mode longgar (default): hanya periksa yang bisa disimpulkan |
| `# pyre-declare` | Hanya tipe yang dideklarasikan yang diperiksa |

```python
# pyre-strict

def tambah(a: int, b: int) -> int:
    return a + b
```

Tanpa `# pyre-strict`, file tetap diperiksa tetapi lebih banyak kebebasan.

## Anotasi Dasar

```python
def kali(a: int, b: int) -> int:
    return a * b


nama: str = "Andi"
umur: int = 25
nilai: float = 90.5
aktif: bool = True
```

Koleksi:

```python
angka: list[int] = [1, 2, 3]
nilai: dict[str, int] = {"Andi": 90}
unik: set[str] = {"a", "b"}
pasangan: tuple[int, str] = (1, "satu")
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

Tanpa pengecekan `is not None`, Pyre melaporkan error karena `nama` bisa `None`.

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

## Contoh Error Tipe

```python
def kali(a: int, b: int) -> int:
    return a * b


hasil: int = kali(1, "2")
```

Saat `pyre check` dijalankan, Pyre melaporkan baris `kali(1, "2")` karena argumen kedua bertipe `str`, padahal diminta `int`.

```text
contoh.py:5:5 Incompatible parameter type [6]: Expected `int` for 2nd positional only parameter `b`, got `str`.
```

Teks pesan bisa berbeda tergantung versi Pyre.

## Mengabaikan Error

Pyre punya komentar khusus untuk menandai atau mengabaikan error.

```python
def kali(a: int, b: int) -> int:
    return a * b


# pyre-ignore[6]
hasil = kali(1, "2")

# pyre-fixme[6]: Fungsi ini menerima str dari library lama
hasil2 = kali(1, "2")

# type: ignore  (bentuk umum, juga dikenali)
hasil3 = kali(1, "2")   # type: ignore

print(hasil, hasil2, hasil3)      # 2 2 2 (hasil kali int dengan str)
```

| Bentuk | Kapan dipakai |
| --- | --- |
| `# pyre-ignore[kode]` | Abaikan error di baris ini |
| `# pyre-fixme[kode]` | Abaikan sementara, ditandai untuk diperbaiki |
| `# type: ignore` | Bentuk standar lintas checker |

Gunakan seperlunya. Error yang diabaikan tanpa alasan bisa menutupi bug.

## Pyre Query

Saat daemon berjalan, `pyre query` bisa menampilkan tipe yang disimpulkan Pyre.

```bash
pyre query "types(path='app.py')"
pyre query "reveal_type(x)"
```

Ini membantu memahami kenapa Pyre menganggap suatu ekspresi bertipe tertentu.

## Pyre di CI

```yaml
# .github/workflows/typecheck.yml
name: typecheck
on: [push, pull_request]
jobs:
  pyre:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: pip install pyre-check
      - run: pyre check
```

Pastikan `.pyre_configuration` ada di root proyek agar CI memakai konfigurasi yang sama.

## Pyre vs. Alat Lain

| Alat | Pembuat | Kelebihan | Catatan |
| --- | --- | --- | --- |
| `mypy` | Proyek mypy | Paling umum, mudah | Lebih lambat di repo raksasa |
| `pyright` | Microsoft | Cepat, VS Code | Ditulis dalam TypeScript |
| **Pyre** | Meta | Cepat, query, taint | Setup lebih rumit |
| `pyrefly` | Meta | Baru, sangat cepat | Penerus arah Pyre |

## Kesalahan yang Sering Terjadi

* **Mengira Pyre memeriksa saat runtime** → Pyre hanya alat static. Untuk validasi runtime, pakai Pydantic.
* **Menjalankan `pyre check` tanpa `pyre init`** → konfigurasi tidak ditemukan. Jalankan `pyre init` di root proyek.
* **Folder `source_directories` salah** → file tidak diperiksa. Cek `.pyre_configuration`.
* **Lupa `# pyre-strict`** → fungsi tanpa anotasi tidak dilaporkan sebagai error.
* **Watchman tidak terpasang** → Pyre memakai mode lambat atau memberi peringatan. Pasang watchman atau abaikan.
* **Menandai semua error dengan `# pyre-ignore`** → bug tersembunyi. Perbaiki dulu, batasi ignore dengan kode error.
* **Daemon masih jalan dengan konfigurasi lama** → jalankan `pyre stop` lalu `pyre check` lagi.
* **Mengira `.pyre_configuration` otomatis dibaca dari subfolder** → jalankan perintah dari root proyek atau tunjuk file konfigurasi.
* **Error `pyre` tidak ditemukan** → `pip install pyre-check` belum dijalankan di environment yang sama.
* **Menamai file proyek `typing.py`** → menutupi modul bawaan `typing`. Ganti nama file.
* **Mengharapkan pesan error sama persis dengan mypy** → kode error dan teks Pyre berbeda. Sesuaikan dokumentasi tim.

## Ringkasan

| Konsep | Intinya |
| --- | --- |
| `pip install pyre-check` | Pasang Pyre |
| `pyre init` | Buat `.pyre_configuration` |
| `pyre check` | Periksa tipe proyek |
| `pyre query` | Tanya tipe ke daemon |
| `# pyre-strict` | Mode ketat per file |
| `# pyre-ignore[kode]` | Abaikan error tertentu |
| `# pyre-fixme[kode]` | Tandai error untuk diperbaiki |

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
