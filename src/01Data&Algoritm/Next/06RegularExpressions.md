# Regular Expressions

**Regular expression (regex)** adalah pola untuk mencari, memeriksa, dan mengubah teks. Pola ditulis sekali, lalu dipakai untuk mencocokkan banyak teks sekaligus.

Regex dipakai untuk validasi email, ambil nomor telepon, pecah log, dan bersihkan data. Di Python, regex ada di modul `re`.

Contoh lengkap yang bisa langsung dijalankan ada di [06RegularExpressions.py](./06RegularExpressions.py).

## Raw String

Selalu tulis pola dengan awalan `r`: `r"\d+"`. Tanpa `r`, tanda `\` dibaca Python sebagai escape, sehingga `\d` bisa salah arti.

```python
import re

print(re.findall(r"\d+", "ada 12 dan 345"))   # ['12', '345']
```

## Fungsi Utama `re`

| Fungsi | Tugas | Hasil |
| --- | --- | --- |
| `re.search(pola, teks)` | Cari kecocokan pertama di mana saja | Match object atau `None` |
| `re.match(pola, teks)` | Cek kecocokan **di awal** teks | Match object atau `None` |
| `re.fullmatch(pola, teks)` | Cocok satu teks penuh | Match object atau `None` |
| `re.findall(pola, teks)` | Semua kecocokan | `list` string |
| `re.finditer(pola, teks)` | Semua kecocokan | iterator Match object |
| `re.sub(pola, ganti, teks)` | Ganti teks yang cocok | string baru |
| `re.split(pola, teks)` | Pecah teks | `list` string |
| `re.compile(pola)` | Simpan pola agar dipakai ulang | pola siap pakai |

```python
teks = "Nomor saya 0812-3456-7890, hubungi sore."

print(re.search(r"0812", teks).group())     # 0812
print(re.match(r"Nomor", teks).group())     # Nomor
print(re.match(r"saya", teks))               # None — bukan di awal
print(re.fullmatch(r"\d+", "12345").group()) # 12345
print(re.fullmatch(r"\d+", "123a"))          # None
```

**`match` hanya mencocokkan dari awal.** Untuk mencari di mana saja, pakai `search`.

## findall dan finditer

```python
teks = "Hubungi 0812-3456-7890 atau 0821-1111-2222 malam ini."

print(re.findall(r"\d{4}-\d{4}-\d{4}", teks))
# ['0812-3456-7890', '0821-1111-2222']

for m in re.finditer(r"\d{4}-\d{4}-\d{4}", teks):
    print(m.group(), "di posisi", m.start(), "..", m.end())
```

`finditer` memberi Match object, jadi posisi (`start`, `end`) dan grup bisa dibaca.

## Kelas Karakter

| Pola | Arti | Contoh cocok |
| --- | --- | --- |
| `\d` | Satu digit | `0`–`9` |
| `\D` | Bukan digit | `a` |
| `\w` | Huruf, angka, `_` | `kata_1` |
| `\W` | Bukan `\w` | `-`, `!` |
| `\s` | Spasi, tab, newline | `" "` |
| `\S` | Bukan spasi | `a` |
| `.` | Satu karakter apa saja (kecuali newline) | `x` |
| `[aeiou]` | Salah satu dari | `e` |
| `[a-z]` | Huruf kecil | `m` |
| `[^aeiou]` | Bukan salah satu | `b` |

```python
print(re.findall(r"\d+", "ada 12 dan 345"))        # ['12', '345']
print(re.findall(r"\w+", "kata_1! kata-2"))        # ['kata_1', 'kata', '2']
print(re.findall(r"[aeiou]", "belajar python"))     # ['e', 'a', 'a', 'o']
print(re.findall(r"[A-Z][a-z]+", "Andi dan Budi")) # ['Andi', 'Budi']
```

## Kuantifier: Berapa Kali Muncul

| Kuantifier | Arti |
| --- | --- |
| `a*` | 0 atau lebih |
| `a+` | 1 atau lebih |
| `a?` | 0 atau 1 |
| `a{3}` | Tepat 3 |
| `a{2,4}` | 2 sampai 4 |
| `a{2,}` | 2 atau lebih |

```python
print(re.findall(r"a+", "baaac"))     # ['aaa']
print(re.findall(r"a{2}", "baaac"))   # ['aa']
print(re.findall(r"[0-9]{2,4}", "1 22 333 4444 55555"))  # ['22', '333', '4444']
```

## Anchor: Posisi Tertentu

| Anchor | Arti |
| --- | --- |
| `^` | Awal teks (atau awal baris dengan flag `MULTILINE`) |
| `$` | Akhir teks (atau akhir baris) |
| `\b` | Batas kata |

```python
baris = "awal tengah akhir"

print(bool(re.search(r"^awal", baris)))     # True
print(bool(re.search(r"akhir$", baris)))    # True
print(re.findall(r"\bakhir\b", baris))      # ['akhir']
```

## Grup dan Alternasi

Tanda kurung `(...)` membuat **grup**. Isi tiap grup bisa diambil sendiri.

```python
m = re.search(r"(\d{2})-(\d{2})-(\d{4})", "tanggal 17-08-2026")

print(m.group(1))    # 17
print(m.group(2))    # 08
print(m.group(3))    # 2026
print(m.groups())    # ('17', '08', '2026')
```

Tanda pipa `|` berarti "atau":

```python
print(re.findall(r"kucing|anjing", "kucing dan anjing main"))
# ['kucing', 'anjing']
```

### Named Group

Beri nama grup dengan `(?P<nama>...)`:

```python
pola = r"(?P<hari>\d{2})-(?P<bulan>\d{2})-(?P<tahun>\d{4})"
m = re.search(pola, "tanggal 17-08-2026")

print(m.group("hari"))     # 17
print(m.groupdict())       # {'hari': '17', 'bulan': '08', 'tahun': '2026'}
```

### Referensi Balik

`\1` merujuk ke grup pertama. Cocok untuk mencari kata ulang.

```python
print(re.findall(r"\b(\w+)\s+\1\b", "sama sama sekali tidak tidak"))
# ['sama', 'tidak']
```

## sub: Ganti Teks

```python
print(re.sub(r"\d", "#", "kode 1234"))           # 'kode ####'
print(re.sub(r"(\w+)@(\w+)\.com", r"\1 [at] \2.com", "andi@mail.com"))
# 'andi [at] mail.com'
```

`sub` juga bisa memakai fungsi:

```python
def ganti_kapital(m):
    return m.group().upper()


print(re.sub(r"\b\w+\b", ganti_kapital, "halo dunia"))   # 'HALO DUNIA'
```

## split: Pecah Teks

```python
print(re.split(r",\s*", "apel, jeruk,  mangga"))   # ['apel', 'jeruk', 'mangga']
print(re.split(r"[,;]", "apel, jeruk; mangga"))     # ['apel', ' jeruk', ' mangga']
```

## Flag

Flag mengubah cara pola dibaca. Ditulis sebagai argumen terakhir atau setelah `(?i)` di dalam pola.

| Flag | Arti |
| --- | --- |
| `re.I` / `re.IGNORECASE` | Abaikan huruf besar-kecil |
| `re.M` / `re.MULTILINE` | `^` dan `$` berlaku per baris |
| `re.S` / `re.DOTALL` | `.` ikut mencocokkan newline |
| `re.X` / `re.VERBOSE` | Pola boleh multi-baris dan pakai komentar |

```python
print(re.findall(r"python", "Python dan PYTHON", re.I))
# ['Python', 'PYTHON']

teks_multi = "baris1\nbaris2\nbaris3"
print(re.findall(r"^baris\d", teks_multi, re.M))
# ['baris1', 'baris2', 'baris3']

print(re.findall(r"baris1.baris2", teks_multi, re.S))
# ['baris1\nbaris2']
```

Pola yang panjang lebih enak dibaca dengan `VERBOSE`:

```python
pola_tanggal = re.compile(
    r"""
    (?P<hari>\d{2})   # tanggal
    -
    (?P<bulan>\d{2})  # bulan
    -
    (?P<tahun>\d{4})  # tahun
    """,
    re.VERBOSE,
)
```

## Greedy vs. Lazy

Kuantifier bersifat **greedy** (ambil sebanyak mungkin). Tambahkan `?` agar **lazy** (ambil sesedikit mungkin).

```python
teks = "<b>satu</b> dan <b>dua</b>"

print(re.findall(r"<b>.*</b>", teks))    # ['<b>satu</b> dan <b>dua</b>']
print(re.findall(r"<b>.*?</b>", teks))   # ['<b>satu</b>', '<b>dua</b>']
```

## compile: Pola Dipakai Ulang

Jika pola dipakai berkali-kali (misal di dalam loop), simpan dengan `re.compile`.

```python
pola_email = re.compile(r"^[\w.+-]+@[\w-]+\.[\w.-]+$")
pola_telepon = re.compile(r"^08\d{2}-\d{4}-\d{4}$")

print(bool(pola_email.fullmatch("andi@mail.com")))      # True
print(bool(pola_email.fullmatch("bukan-email")))         # False
print(bool(pola_telepon.fullmatch("0812-3456-7890")))    # True
```

## Pola yang Sering Dipakai

| Keperluan | Pola sederhana |
| --- | --- |
| Angka bulat | `r"^-?\d+$"` |
| Angka desimal | `r"^\d+\.\d+$"` |
| Email | `r"^[\w.+-]+@[\w-]+\.[\w.-]+$"` |
| Nomor HP Indonesia | `r"^08\d{2}-\d{4}-\d{4}$"` |
| Tanggal `dd-mm-yyyy` | `r"^\d{2}-\d{2}-\d{4}$"` |
| URL | `r"^https?://[\w.-]+(/.*)?$"` |

Regex sederhana cukup untuk validasi dasar. Untuk validasi email yang lengkap, gunakan library khusus.

## Kesalahan yang Sering Terjadi

* **Menulis pola tanpa `r"..."`** → `\d` tidak terbaca sebagai pola. Selalu pakai raw string.
* **Memakai `re.match` padahal ingin mencari di tengah teks** → `match` hanya cek di awal. Pakai `search`.
* **Mengira `.*` berhenti di akhir kata** → `.*` greedy. Pakai `.*?` untuk lazy.
* **Lupa `^` dan `$` saat validasi** → `fullmatch` atau anchor membuat teks harus cocok penuh.
* **Kurung literal tanpa escape** → `(`, `)`, `.`, `*`, `+`, `?`, `[`, `]` punya arti khusus. Tulis `\(` atau pakai `re.escape(teks)`.
* **Pola terlalu rumit** → regex sulit dibaca dan bisa lambat (catastrophic backtracking). Untuk format kompleks, pertimbangkan parser atau library.
* **`findall` dengan grup** → jika pola punya grup, `findall` mengembalikan isi grup, bukan seluruh kecocokan.
* **Regex untuk HTML/JSON** → jangan. Pakai parser khusus seperti `html.parser` atau `json`.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
