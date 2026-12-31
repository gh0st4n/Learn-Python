# File Handling

**File handling** adalah cara program membaca dan menulis file di penyimpanan komputer. Di Python, file dibuka dengan `open()`, diproses dengan method baca/tulis, lalu ditutup.

Sebagian besar pekerjaan file memakai `with open(...) as f:` agar file tertutup otomatis. Untuk data terstruktur, ada modul `json` dan `csv`. Untuk mengelola path, ada `pathlib`.

Contoh lengkap yang bisa langsung dijalankan ada di [FileHandling.py](./FileHandling.py). Daftar isi ada di [00INDEX.md](./00INDEX.md).

## Membuka File: `open()` dan `with`

```python
with open("catatan.txt", "w", encoding="utf-8") as f:
    f.write("Baris pertama\n")
    f.write("Baris kedua\n")

with open("catatan.txt", "r", encoding="utf-8") as f:
    isi = f.read()

print(isi, end="")
print("jumlah karakter:", len(isi))
```

`with` memastikan file ditutup walaupun terjadi error di dalam blok. Tanpa `with`, file harus ditutup manual dengan `f.close()`.

## Mode File

| Mode | Arti |
| --- | --- |
| `"r"` | Baca (default), error jika file tidak ada |
| `"w"` | Tulis, membuat file baru atau **menimpa** isi lama |
| `"a"` | Tambah di akhir file, membuat file jika belum ada |
| `"x"` | Buat file baru, error jika sudah ada |
| `"r+"` | Baca dan tulis, file harus sudah ada |
| `"b"` | Mode biner (gabung: `"rb"`, `"wb"`) |
| `"t"` | Mode teks (default, gabung: `"rt"`) |

```python
with open("mode.txt", "w", encoding="utf-8") as f:
    f.write("awal\n")
with open("mode.txt", "a", encoding="utf-8") as f:
    f.write("tambahan\n")
with open("mode.txt", "r", encoding="utf-8") as f:
    print(repr(f.read()))

try:
    with open("mode.txt", "x", encoding="utf-8") as f:
        f.write("tidak akan jalan")
except FileExistsError:
    print("mode 'x' menolak menimpa file yang sudah ada")
```

> Hati-hati: mode `"w"` langsung mengosongkan file yang sudah ada. Jika ragu, cek dulu dengan `Path.exists()`.

## Cara Membaca File

```python
with open("angka.txt", "w", encoding="utf-8") as f:
    f.write("satu\ndua\ntiga\n")

with open("angka.txt", "r", encoding="utf-8") as f:
    print("readline()  :", repr(f.readline()))

with open("angka.txt", "r", encoding="utf-8") as f:
    print("readlines() :", [baris.strip() for baris in f.readlines()])

with open("angka.txt", "r", encoding="utf-8") as f:
    print("iterasi     :", [baris.strip() for baris in f])
```

| Method | Hasil |
| --- | --- |
| `f.read()` | Semua isi sebagai satu string |
| `f.read(n)` | `n` karakter pertama |
| `f.readline()` | Satu baris |
| `f.readlines()` | List semua baris |
| `for baris in f` | Iterasi baris satu per satu |

Untuk file besar, iterasi baris (`for baris in f`) lebih hemat memori daripada `f.read()`.

## Encoding

```python
teks = "Halo, café — 日本語"
with open("unicode.txt", "w", encoding="utf-8") as f:
    f.write(teks)

with open("unicode.txt", "r", encoding="utf-8") as f:
    print(f.read())
```

Selalu sebutkan `encoding="utf-8"` saat membuka file teks. Tanpa itu, Python memakai encoding bawaan sistem yang bisa berbeda antara Windows, Linux, dan macOS.

## Menulis File

```python
with open("daftar.txt", "w", encoding="utf-8") as f:
    f.write("Andi\n")

with open("daftar.txt", "a", encoding="utf-8") as f:
    f.write("Budi\n")

with open("daftar.txt", "r", encoding="utf-8") as f:
    print(f.read(), end="")
```

Method tulis:

| Method | Fungsi |
| --- | --- |
| `f.write(teks)` | Tulis satu string |
| `f.writelines(list_teks)` | Tulis banyak string (tanpa menambah newline) |

`writelines()` tidak menambahkan `\n`. Tambahkan sendiri di tiap item, misalnya `["Andi\n", "Budi\n"]`.

## JSON

Modul `json` membaca dan menulis data berbentuk JSON (`dict`, `list`, `str`, `int`, `float`, `bool`, `None`).

```python
import json

data = {"nama": "Andi", "usia": 25, "hobi": ["baca", "koding"]}

with open("data.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

with open("data.json", "r", encoding="utf-8") as f:
    kembali = json.load(f)

print(kembali)
print("sama?", kembali == data)
```

| Fungsi | Kegunaan |
| --- | --- |
| `json.dump(obj, f)` | Tulis objek ke file |
| `json.load(f)` | Baca objek dari file |
| `json.dumps(obj)` | Ubah objek ke string JSON |
| `json.loads(teks)` | Ubah string JSON ke objek |

`indent=2` membuat JSON mudah dibaca. `ensure_ascii=False` menjaga karakter non-ASCII tetap apa adanya.

## CSV

Modul `csv` membaca dan menulis file CSV (*comma-separated values*).

```python
import csv

baris = [
    ["nama", "nilai"],
    ["Andi", 90],
    ["Budi", 85],
]

with open("siswa.csv", "w", encoding="utf-8", newline="") as f:
    penulis = csv.writer(f)
    penulis.writerows(baris)

with open("siswa.csv", "r", encoding="utf-8", newline="") as f:
    pembaca = csv.DictReader(f)
    hasil = list(pembaca)

print(hasil)
```

| Fungsi | Kegunaan |
| --- | --- |
| `csv.writer(f)` | Tulis baris list |
| `csv.reader(f)` | Baca baris jadi list |
| `csv.DictWriter(f, fieldnames=...)` | Tulis memakai dict |
| `csv.DictReader(f)` | Baca jadi list dict |

Selalu pakai `newline=""` saat membuka file CSV agar tidak muncul baris kosong ganda.

## pathlib

`pathlib.Path` adalah cara modern untuk mengelola path file dan folder.

```python
from pathlib import Path

folder = Path("data")
folder.mkdir(exist_ok=True)

file = folder / "contoh.txt"
file.write_text("isi dari pathlib", encoding="utf-8")

print(file.name)          # contoh.txt
print(file.parent.name)   # data
print(file.suffix)        # .txt
print(file.exists())      # True
print(file.read_text(encoding="utf-8"))
```

| Method / atribut | Fungsi |
| --- | --- |
| `Path("a/b")` | Buat objek path |
| `p / "file.txt"` | Gabung path |
| `p.parent` | Folder induk |
| `p.name` | Nama file |
| `p.suffix` | Ekstensi |
| `p.exists()` | Cek ada |
| `p.mkdir(exist_ok=True)` | Buat folder |
| `p.read_text()` / `p.write_text()` | Baca/tulis teks singkat |
| `p.rename(tujuan)` | Ganti nama/pindah |
| `p.unlink()` | Hapus file |
| `p.glob("*.txt")` | Cari file di folder itu |
| `p.rglob("*.txt")` | Cari file rekursif |

```python
from pathlib import Path

for p in sorted(Path(".").glob("*.txt")):
    print(p.name)
```

## File Biner

Mode biner dipakai untuk gambar, audio, PDF, atau data mentah. Isinya `bytes`, bukan `str`.

```python
with open("data.bin", "wb") as f:
    f.write(bytes([0, 1, 2, 255]))

with open("data.bin", "rb") as f:
    data = f.read()

print(data)
print("panjang:", len(data))
```

Jangan pakai `encoding` pada mode biner.

## Menangani Error

```python
from pathlib import Path

try:
    with open("tidak_ada.txt", "r", encoding="utf-8") as f:
        f.read()
except FileNotFoundError:
    print("File tidak ditemukan")

try:
    with open(Path("."), "r", encoding="utf-8") as f:
        f.read()
except IsADirectoryError:
    print("Path adalah folder, bukan file")
```

| Exception | Penyebab |
| --- | --- |
| `FileNotFoundError` | File tidak ada |
| `FileExistsError` | Mode `x` / `mkdir` pada yang sudah ada |
| `IsADirectoryError` | Membuka folder sebagai file |
| `PermissionError` | Tidak punya izin akses |
| `UnicodeDecodeError` | Encoding file tidak cocok |

## File Sementara

```python
from tempfile import TemporaryDirectory
from pathlib import Path

with TemporaryDirectory() as folder:
    p = Path(folder) / "sementara.txt"
    p.write_text("isi sementara", encoding="utf-8")
    print(p.read_text(encoding="utf-8"))
```

Folder sementara otomatis dihapus setelah blok `with` selesai. Cocok untuk demo dan test.

## Kesalahan yang Sering Terjadi

* **Lupa `with` atau `close()`** → file tetap terbuka, perubahan bisa belum tersimpan, dan di Windows file tidak bisa dihapus.
* **Mengira mode `"w"` menambah isi** → `"w"` menimpa file. Pakai `"a"` untuk menambah.
* **Tidak menyebut `encoding="utf-8"`** → karakter seperti `é` atau `日本語` bisa rusak atau error di Windows.
* **Membuka CSV tanpa `newline=""`** → muncul baris kosong ganda. Pakai `newline=""`.
* **`write()` dengan angka atau list** → `TypeError`. Ubah dulu ke string atau gabungkan.
* **`writelines()` tanpa `\n`** → semua item menempel dalam satu baris.
* **Menulis path dengan `"folder\\file.txt"`** → berisiko di OS lain. Pakai `pathlib.Path` atau `os.path.join`.
* **`FileNotFoundError` saat mode `"r"`** → file belum ada. Buat dulu atau tangkap dengan `try/except`.
* **Membaca file biner sebagai teks** → `UnicodeDecodeError`. Pakai mode `"rb"`.
* **Tidak menghapus/menutup file sementara di folder proyek** → folder kotor. Pakai `tempfile.TemporaryDirectory`.
* **Menamai file proyek `glob.py`** → menutupi modul bawaan `glob` yang dipakai `pathlib`, sehingga `from pathlib import Path` bisa gagal. Ganti nama file atau hapus folder skrip dari `sys.path`.
* **Menganggap `Path("file")` mengecek keberadaan file** → `Path` hanya objek path. Cek dengan `.exists()`.

## Ringkasan

| Konsep | Contoh |
| --- | --- |
| Buka file | `with open("file.txt", "r", encoding="utf-8") as f:` |
| Baca semua | `f.read()` |
| Baca baris | `for baris in f` |
| Tulis | `f.write("teks\n")` |
| Tambah | mode `"a"` |
| JSON | `json.dump` / `json.load` |
| CSV | `csv.writer` / `csv.DictReader` |
| Path | `pathlib.Path` |
| Biner | mode `"rb"` / `"wb"` |
| Sementara | `tempfile.TemporaryDirectory` |

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
