# glob

**glob** adalah modul bawaan Python untuk mencari file dan folder berdasarkan **pola nama** (*wildcard*). Pola memakai karakter seperti `*`, `?`, dan `[]`, mirip perintah `ls *.py` di terminal.

Modul ini berguna saat program perlu mengambil banyak file sekaligus: semua `.csv` di folder, semua gambar di subfolder, atau semua file Python dalam proyek.

Contoh kode pendamping ada di [glob.py](./glob.py). Daftar isi ada di [00INDEX.md](./00INDEX.md).

## Pola Dasar

| Pola | Arti | Contoh cocok |
| --- | --- | --- |
| `*` | Nol atau lebih karakter apa saja | `*.txt` → `a.txt`, `data.txt` |
| `?` | Tepat satu karakter | `data?.csv` → `data1.csv` |
| `[abc]` | Satu karakter dari pilihan | `[ab].txt` → `a.txt`, `b.txt` |
| `[a-z]` | Satu karakter dari rentang | `[a-c].txt` |
| `[!abc]` | Satu karakter selain pilihan | `[!a].txt` → `b.txt` |
| `**` | Semua folder rekursif (dengan `recursive=True`) | `**/*.py` |

## Mengimpor glob

```python
import glob

print(glob.__name__)
print(glob.glob("*.txt"))       # daftar file .txt di folder saat ini
```

`glob.glob()` mengembalikan `list` berisi string path. Jika tidak ada yang cocok, hasilnya `[]`.

## Pola Bintang `*`

```python
import glob
from pathlib import Path

Path("a.txt").write_text("A", encoding="utf-8")
Path("b.txt").write_text("B", encoding="utf-8")
Path("c.py").write_text("print('c')", encoding="utf-8")

print(glob.glob("*.txt"))
print(glob.glob("*.py"))
print(glob.glob("*.docx"))      # tidak ada yang cocok -> []
```

`*` hanya mencari di folder yang ditunjuk, tidak masuk ke subfolder.

## Tanda Tanya dan Kurung Siku

```python
import glob
from pathlib import Path

for nama in ["catatan1.txt", "catatan2.txt", "a.txt", "b.txt", "c.py"]:
    Path(nama).write_text("isi", encoding="utf-8")

print(glob.glob("catatan?.txt"))      # ['catatan1.txt', 'catatan2.txt']
print(glob.glob("[ab].txt"))          # ['a.txt', 'b.txt']
print(glob.glob("[a-c].*"))           # a.txt, b.txt, c.py
```

| Pola | Arti |
| --- | --- |
| `?` | Tepat satu karakter |
| `[abc]` | Salah satu dari `a`, `b`, `c` |
| `[a-z]` | Rentang huruf kecil |
| `[0-9]` | Rentang angka |
| `[!a]` | Bukan `a` |

## Rekursif dengan `**`

```python
import glob
from pathlib import Path

Path("sub/dalam").mkdir(parents=True, exist_ok=True)
Path("c.py").write_text("print('c')", encoding="utf-8")
Path("sub/script.py").write_text("print('sub')", encoding="utf-8")
Path("sub/dalam/e.py").write_text("print('e')", encoding="utf-8")

print(sorted(glob.glob("*.py")))
print(sorted(glob.glob("**/*.py", recursive=True)))
```

Keluaran kira-kira:

```text
['c.py']
['c.py', 'sub/dalam/e.py', 'sub/script.py']
```

| Kode | Hasil |
| --- | --- |
| `glob.glob("**/*.py", recursive=True)` | Semua `.py` di semua subfolder |
| `glob.glob("**/*.py")` tanpa `recursive=True` | `**` dianggap `*` biasa, tidak rekursif |

> File dan folder tersembunyi (diawali titik, misalnya `.env` atau `.git`) tidak ikut oleh `*`. Di Python 3.11+ ada opsi `include_hidden=True` jika ingin menyertakan.

## root_dir

Sejak Python 3.10, `glob` bisa mencari di folder lain tanpa mengubah folder kerja (`chdir`).

```python
import glob
from pathlib import Path

folder = Path("data")
folder.mkdir(exist_ok=True)
(folder / "satu.csv").write_text("a,b\n1,2\n", encoding="utf-8")
(folder / "dua.csv").write_text("a,b\n3,4\n", encoding="utf-8")
(folder / "catatan.txt").write_text("teks", encoding="utf-8")

print(sorted(glob.glob("*.csv", root_dir=folder)))
print(sorted(glob.glob("*.txt", root_dir=folder)))
```

Path yang dikembalikan relatif terhadap `root_dir`, bukan path lengkap.

## iglob: Iterator

`glob.iglob()` mengembalikan **iterator**, bukan list. Cocok untuk folder dengan sangat banyak file karena tidak memuat semuanya ke memori sekaligus.

```python
import glob
from pathlib import Path

for nama in ["a.txt", "b.txt", "c.txt"]:
    Path(nama).write_text("isi", encoding="utf-8")

it = glob.iglob("*.txt")
print(type(it).__name__)        # generator / iterator
print(sorted(it))               # ['a.txt', 'b.txt', 'c.txt']
```

Perhatikan: iterator hanya bisa dipakai sekali. Setelah dihabiskan, panggil `iglob` lagi jika perlu.

## glob.escape: Nama dengan Karakter Khusus

Jika nama file mengandung `*`, `?`, atau `[`, pola akan salah tafsir. `glob.escape()` melindungi karakter itu.

```python
import glob
from pathlib import Path

Path("[1].txt").write_text("kurung", encoding="utf-8")

print(glob.glob("[1].txt"))              # [] karena [1] dianggap pilihan karakter
print(glob.escape("[1].txt"))            # '[[]1].txt'
print(glob.glob(glob.escape("[1].txt")))  # ['[1].txt']
```

Gunakan `glob.escape()` saat nama file berasal dari input pengguna atau data luar.

## glob vs. pathlib

```python
from pathlib import Path

for nama in ["a.txt", "b.txt"]:
    Path(nama).write_text("isi", encoding="utf-8")
Path("sub").mkdir(exist_ok=True)
Path("sub/c.py").write_text("print('c')", encoding="utf-8")

print(sorted(p.name for p in Path(".").glob("*.txt")))
print(sorted(str(p) for p in Path(".").rglob("*.py")))
```

| Kebutuhan | `glob` | `pathlib` |
| --- | --- | --- |
| Hasil | String path | Objek `Path` |
| Rekursif | `**` + `recursive=True` | `rglob()` |
| Folder lain | `root_dir=` | `Path(folder).glob()` |
| Gabung dengan operasi file | Perlu ubah ke `Path` | Langsung method `Path` |

Jika kode sudah memakai `pathlib`, `Path.glob()`/`Path.rglob()` sering lebih nyaman.

## Menyaring Hasil Lebih Lanjut

`glob` hanya mencocokkan nama. Untuk menyaring berdasarkan ukuran, tanggal, atau isi, filter hasilnya dengan `Path`.

```python
import glob
from pathlib import Path

Path("besar.txt").write_text("x" * 100, encoding="utf-8")
Path("kecil.txt").write_text("x", encoding="utf-8")

for nama in sorted(glob.glob("*.txt")):
    p = Path(nama)
    print(f"{p.name}: {p.stat().st_size} byte")
```

## Kesalahan yang Sering Terjadi

* **Menamai file proyek `glob.py`** → menutupi modul bawaan `glob`. `import glob` akan mengimpor file proyek, dan `pathlib` juga bisa gagal. Ganti nama file atau hapus folder skrip dari `sys.path`.
* **Lupa `recursive=True`** → `**/*.py` tidak masuk subfolder.
* **Mengira `**` otomatis rekursif** → harus disertai `recursive=True`.
* **Mencari file tersembunyi dengan `*`** → file berawalan titik tidak ikut. Pakai `include_hidden=True` (Python 3.11+) atau pola eksplisit.
* **Mengira `glob` mencari isi file** → `glob` hanya mencocokkan nama. Untuk isi, pakai `grep` Python atau baca filenya.
* **Hasil `glob` relatif terhadap folder kerja** → jika program berjalan dari folder lain, hasilnya bisa beda. Pakai `root_dir=` atau path absolut.
* **Nama file berisi `[` atau `*`** → pola salah tafsir. Pakai `glob.escape()`.
* **Butuh path absolut** → `glob.glob` mengembalikan path relatif sesuai pola. Ubah dengan `Path(p).resolve()`.
* **Mengira `iglob` bisa dipakai berulang** → iterator habis setelah sekali pakai.
* **Hasil `glob` tidak berurutan** → urutan bergantung sistem file. Selalu `sorted()` jika butuh urutan tetap.
* **`glob` dengan pola dari pengguna tanpa escape** → pengguna bisa tak sengaja (atau sengaja) mencocokkan lebih banyak file. Gunakan `glob.escape()`.

## Ringkasan

| Kode | Fungsi |
| --- | --- |
| `glob.glob("*.txt")` | Semua `.txt` di folder ini |
| `glob.glob("**/*.py", recursive=True)` | Semua `.py` rekursif |
| `glob.iglob(...)` | Versi iterator |
| `glob.escape(nama)` | Escape karakter wildcard |
| `root_dir=folder` | Cari di folder lain |
| `include_hidden=True` | Sertakan file tersembunyi (3.11+) |
| `Path.glob()` / `Path.rglob()` | Alternatif `pathlib` |

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
