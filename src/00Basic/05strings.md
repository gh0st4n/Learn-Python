# Working with Strings

**String** adalah tipe data untuk menyimpan teks, yaitu urutan karakter. Di Python, string dibuat dengan mengapit teks memakai tanda kutip tunggal (`'`), tanda kutip ganda (`"`), atau tanda kutip rangkap tiga (`'''` / `"""`).

String bersifat **immutable**: isinya tidak bisa diubah setelah dibuat. Semua metode string mengembalikan string **baru**, bukan mengubah string aslinya.

Contoh lengkap yang bisa langsung dijalankan ada di [05strings.py](./05strings.py).

## Cara Membuat String

| Cara | Contoh | Kegunaan |
| --- | --- | --- |
| Kutip tunggal | `'Halo'` | Teks biasa |
| Kutip ganda | `"Halo"` | Teks yang berisi `'` |
| Kutip rangkap tiga | `"""Halo"""` | Teks banyak baris |
| `str()` | `str(123)` | Ubah nilai lain menjadi string |

```python
satu = 'Halo'
dua = "Halo"
tiga = """Baris pertama
Baris kedua"""

print(satu == dua)      # True
print(tiga)
# Baris pertama
# Baris kedua
```

Gunakan kutip ganda di luar jika teks berisi kutip tunggal, dan sebaliknya.

```python
print("It's mine")      # It's mine
print('Dia bilang "halo"')  # Dia bilang "halo"
```

## Escape Character

Karakter khusus ditulis dengan garis miring terbalik (`\`).

| Escape | Arti |
| --- | --- |
| `\n` | Baris baru (*newline*) |
| `\t` | Tab |
| `\\` | Garis miring terbalik |
| `\'` | Kutip tunggal |
| `\"` | Kutip ganda |

```python
print("Nama:\tBudi")
print("Baris 1\nBaris 2")
print("Lokasi: C:\\Users\\Budi")
```

Tambahkan `r` di depan string (*raw string*) agar `\` dibaca apa adanya, misalnya untuk *path* atau regex.

```python
print(r"C:\Users\Budi")   # C:\Users\Budi
```

## Panjang dan Pengindeksan

Fungsi `len()` memberi jumlah karakter. Setiap karakter punya indeks mulai dari `0` di depan, atau `-1` di belakang.

```python
teks = "Python"

print(len(teks))    # 6
print(teks[0])      # P
print(teks[1])      # y
print(teks[-1])     # n
```

```
 P  y  t  h  o  n
 0  1  2  3  4  5
-6 -5 -4 -3 -2 -1
```

Indeks di luar jangkauan memicu `IndexError`.

```python
teks[10]
# IndexError: string index out of range
```

## Slicing (Memotong String)

Bentuk umum: `teks[mulai:selesai:langkah]`. Indeks `selesai` **tidak** ikut diambil.

| Bentuk | Arti |
| --- | --- |
| `teks[2:5]` | Karakter indeks 2 sampai 4 |
| `teks[:3]` | Dari awal sampai indeks 2 |
| `teks[3:]` | Dari indeks 3 sampai akhir |
| `teks[:]` | Salinan seluruh string |
| `teks[::2]` | Setiap 2 karakter |
| `teks[::-1]` | String terbalik |

```python
teks = "Python"

print(teks[0:3])    # Pyt
print(teks[:3])     # Pyt
print(teks[3:])     # hon
print(teks[::2])    # Pto
print(teks[::-1])   # nohtyP
```

Slicing yang melewati batas **tidak** error, hasilnya hanya dipotong.

```python
print(teks[0:100])  # Python
```

## Menggabungkan dan Mengulang

| Operator | Contoh | Hasil |
| --- | --- | --- |
| `+` | `"Halo " + "Budi"` | `Halo Budi` |
| `*` | `"ab" * 3` | `ababab` |

```python
depan = "Halo"
belakang = "Budi"

print(depan + " " + belakang)   # Halo Budi
print("-" * 20)                 # --------------------
```

`+` hanya bisa menggabungkan string dengan string. Untuk angka, ubah dulu dengan `str()` atau pakai f-string.

```python
"Umur: " + 20
# TypeError: can only concatenate str (not "int") to str

"Umur: " + str(20)              # Umur: 20
f"Umur: {20}"                   # Umur: 20
```

## f-string (Format String)

f-string adalah cara paling ringkas dan paling sering dipakai untuk menyisipkan nilai ke dalam teks. Awali string dengan `f` atau `F`, lalu tulis variabel di dalam `{}`.

```python
nama = "Budi"
umur = 20

print(f"Nama saya {nama}, umur {umur} tahun.")
# Nama saya Budi, umur 20 tahun.
```

Di dalam `{}` bisa ditulis ekspresi dan format.

```python
harga = 12500.5

print(f"{harga:.2f}")       # 12500.50  (2 angka desimal)
print(f"{harga:,.2f}")      # 12,500.50 (pakai pemisah ribuan)
print(f"{nama:>10}")        # "      Budi" (rata kanan)
print(f"{nama:<10}|")       # "Budi      |" (rata kiri)
print(f"{3.14159:.3f}")     # 3.142
print(f"{255:x}")           # ff (heksadesimal)
print(f"{0.75:.0%}")        # 75%
```

## Metode String yang Sering Dipakai

### Mengubah Huruf

| Metode | Contoh | Hasil |
| --- | --- | --- |
| `upper()` | `"halo".upper()` | `HALO` |
| `lower()` | `"HALO".lower()` | `halo` |
| `title()` | `"budi santoso".title()` | `Budi Santoso` |
| `capitalize()` | `"halo dunia".capitalize()` | `Halo dunia` |
| `swapcase()` | `"HaLO".swapcase()` | `hAlo` |
| `casefold()` | `"HAŁO".casefold()` | `hało` (lebih kuat dari `lower()`) |

### Memeriksa Isi

| Metode | Hasil `True` jika |
| --- | --- |
| `startswith("Py")` | diawali `"Py"` |
| `endswith(".py")` | diakhiri `".py"` |
| `isdigit()` | semua karakter angka |
| `isalpha()` | semua karakter huruf |
| `isalnum()` | semua karakter huruf atau angka |
| `isspace()` | semua karakter spasi |
| `islower()` / `isupper()` | semua huruf kecil / besar |

```python
print("Python".startswith("Py"))    # True
print("file.py".endswith(".py"))    # True
print("12345".isdigit())            # True
print("abc".isalpha())              # True
```

### Membersihkan Spasi

```python
teks = "  Halo Budi  "

print(teks.strip())     # "Halo Budi"
print(teks.lstrip())    # "Halo Budi  "
print(teks.rstrip())    # "  Halo Budi"

print("xxHaloxx".strip("x"))   # Halo
```

### Mencari dan Mengganti

| Metode | Kegunaan |
| --- | --- |
| `find("a")` | Posisi pertama, `-1` jika tidak ada |
| `index("a")` | Posisi pertama, `ValueError` jika tidak ada |
| `count("a")` | Jumlah kemunculan |
| `replace("a", "b")` | Ganti semua `a` dengan `b` |
| `in` | Cek apakah substring ada (`True` / `False`) |

```python
teks = "banana"

print(teks.find("an"))        # 1
print(teks.find("xyz"))       # -1
print(teks.count("an"))       # 2
print(teks.replace("a", "o")) # bonono
print("nan" in teks)          # True
```

`replace()` menerima argumen ketiga untuk membatasi jumlah penggantian.

```python
print("aaaa".replace("a", "b", 2))   # bbaa
```

### Memecah dan Menggabungkan

| Metode | Kegunaan |
| --- | --- |
| `split()` | Pecah string menjadi `list` |
| `split(",")` | Pecah pada setiap koma |
| `rsplit(",", 1)` | Pecah dari kanan, maksimal 1 kali |
| `"sep".join(list)` | Gabungkan `list` menjadi string |

```python
data = "apel,anggur,semangka"

print(data.split(","))          # ['apel', 'anggur', 'semangka']
print("a b  c".split())         # ['a', 'b', 'c'] (spasi berlebih diabaikan)

buah = ["apel", "anggur", "semangka"]
print(", ".join(buah))          # apel, anggur, semangka

print("-".join("ABC"))          # A-B-C
```

`split()` tanpa argumen memecah pada semua spasi, termasuk tab dan baris baru.

### Menyusun Teks

| Metode | Kegunaan |
| --- | --- |
| `center(20, "-")` | Letakkan di tengah |
| `zfill(5)` | Tambah `0` di depan |
| `format()` | Format lama sebelum f-string |

```python
print("Judul".center(20, "="))  # =======Judul========
print("42".zfill(5))            # 00042
```

## Iterasi Karakter

String bisa diulang dengan `for`. Setiap perulangan memberi satu karakter.

```python
for huruf in "ABC":
    print(huruf)
# A
# B
# C
```

Untuk membaca indeks sekaligus, pakai `enumerate()`.

```python
for i, huruf in enumerate("ABC", start=1):
    print(i, huruf)
# 1 A
# 2 B
# 3 C
```

## Membandingkan String

Perbandingan memakai urutan abjad berdasarkan nilai Unicode, dan bersifat *case-sensitive*.

```python
print("apel" == "apel")     # True
print("apel" == "Apel")     # False
print("apel" < "jeruk")     # True (a < j)

print("apel".lower() == "APEL".lower())   # True
```

## Konversi ke dan dari String

| Fungsi | Contoh | Hasil |
| --- | --- | --- |
| `str()` | `str(123)` | `"123"` |
| `int()` | `int("123")` | `123` |
| `float()` | `float("3.5")` | `3.5` |
| `list()` | `list("abc")` | `['a', 'b', 'c']` |
| `ord()` | `ord("A")` | `65` |
| `chr()` | `chr(65)` | `"A"` |

```python
print(int("123") + 1)    # 124
print(str(123) + "4")    # 1234

int("abc")
# ValueError: invalid literal for int() with base 10: 'abc'
```

## Kesalahan yang Sering Terjadi

* **`TypeError: can only concatenate str`** → menggabungkan string dengan angka tanpa `str()` atau f-string.
* **Mengubah string lewat indeks** → `teks[0] = "X"` memicu `TypeError`, karena string *immutable*. Buat string baru dengan slicing dan `+`.
* **`IndexError: string index out of range`** → indeks di luar panjang string. Slicing tidak error, pengindeksan error.
* **`ValueError` dari `index()`** → substring tidak ditemukan. Pakai `find()` jika ingin `-1` daripada error.
* **Lupa `join()` butuh `list` berisi string** → `", ".join([1, 2])` error. Ubah dulu dengan `map(str, ...)`.
* **Mengira `replace()` mengubah variabel asli** → hasilnya string baru, harus disimpan: `teks = teks.replace(...)`.
* **Membandingkan string dengan `is`** → `is` membandingkan objek, bukan isi. Pakai `==`.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
