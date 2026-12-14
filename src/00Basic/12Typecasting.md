# Type Casting

**Type casting** adalah mengubah tipe data satu nilai ke tipe lain, misalnya dari `str` ke `int`, atau dari `int` ke `float`. Python menyediakan fungsi bawaan untuk hampir semua tipe dasar.

Ada dua jenis:

* **Implisit** — Python mengubah tipe sendiri saat operasi butuh tipe lain.
* **Eksplisit** — kita memanggil fungsi konversi seperti `int()`, `str()`, `float()`.

Contoh lengkap yang bisa langsung dijalankan ada di [12Typecasting.py](./12Typecasting.py).

## Melihat Tipe Data

```python
nilai = [42, 3.14, "halo", True, [1, 2], (1, 2), {1, 2}, {"a": 1}]

for item in nilai:
    print(item, "->", type(item).__name__)
```

`type(x).__name__` memberi nama tipe dalam bentuk teks. `isinstance()` lebih baik untuk pengecekan.

## Type Casting Implisit

Python menaikkan tipe yang lebih sempit ke tipe yang lebih luas agar operasi bisa jalan.

```python
print(5 + 2.5)      # 7.5   -> int diubah ke float
print(5 / 2)        # 2.5   -> pembagian selalu float
print(5 // 2)       # 2     -> pembagian bulat tetap int
print(True + True)  # 2     -> bool dihitung sebagai int
```

| Operasi | Tipe hasil |
| --- | --- |
| `int + int` | `int` |
| `int + float` | `float` |
| `int / int` | `float` |
| `int // int` | `int` |
| `bool + int` | `int` |

## Konversi ke int()

`int()` membuang bagian desimal, **bukan** membulatkan.

```python
print(int(3.9))      # 3
print(int(-3.9))     # -3, ke arah nol
print(int("42"))     # 42
print(int("  42  ")) # 42, spasi diabaikan
print(int(True))     # 1
```

Bentuk `int(x, basis)` dipakai untuk angka dari basis lain.

```python
print(int("101", 2))    # 5
print(int("17", 8))     # 15
print(int("ff", 16))    # 255
```

## Konversi Gagal ke int()

`int()` hanya menerima string angka bulat. Titik, koma, atau huruf memicu `ValueError`.

```python
int("3.5")
# ValueError: invalid literal for int() with base 10: '3.5'

int("abc")
# ValueError

int("")
# ValueError
```

Solusi untuk string desimal: ubah ke `float` dulu.

```python
print(int(float("3.5")))    # 3
```

Untuk input dari pengguna, pakai `try/except` agar program tidak berhenti.

```python
try:
    umur = int(input("Umur: "))
except ValueError:
    print("Masukkan angka bulat.")
```

## Konversi ke float()

```python
print(float("3.14"))    # 3.14
print(float("10"))      # 10.0
print(float("1e3"))     # 1000.0
print(float(7))         # 7.0
print(float(True))      # 1.0
```

Hati-hati dengan ketelitian float. Angka desimal disimpan dalam biner, jadi hasilnya tidak selalu tepat.

```python
print(0.1 + 0.2)            # 0.30000000000000004
print(round(0.1 + 0.2, 2))  # 0.3
```

Untuk uang atau angka yang butuh ketepatan, pakai `decimal.Decimal`.

## Konversi ke str()

`str()` mengubah nilai apa pun menjadi teks. Ini perlu saat menggabung angka dengan string memakai `+`.

```python
umur = 20

print("umur: " + str(umur) + " tahun")   # umur: 20 tahun
print(f"umur: {umur} tahun")             # cara yang lebih ringkas
```

Menggabung `str` dan `int` tanpa `str()` memicu `TypeError: can only concatenate str (not "int") to str`.

## Konversi ke bool()

Aturan umum: nilai **kosong** atau **nol** menjadi `False`, selain itu `True`.

| Nilai | `bool()` |
| --- | --- |
| `0`, `0.0` | `False` |
| `1`, `-5`, `0.1` | `True` |
| `""` | `False` |
| `"0"`, `" "` | `True` |
| `[]`, `()`, `{}`, `set()` | `False` |
| `[0]`, `(0,)` | `True` |
| `None` | `False` |

```python
print(bool("0"))    # True, karena string tidak kosong
print(bool([]))     # False
print(bool([0]))    # True, list berisi satu item
```

Nilai yang dianggap `False` disebut *falsy*. Daftar lengkapnya: `0`, `0.0`, `""`, `[]`, `()`, `{}`, `set()`, `None`, `False`.

## Konversi ke list(), tuple(), set()

Ketiganya menerima *iterable* seperti string, range, atau koleksi lain.

```python
print(list("halo"))     # ['h', 'a', 'l', 'o']
print(tuple("halo"))    # ('h', 'a', 'l', 'o')
print(set("halo"))      # {'h', 'a', 'l', 'o'}, urutan bebas

angka = [3, 1, 2, 1]
print(set(angka))       # {1, 2, 3}, duplikat hilang
print(sorted(set(angka)))   # [1, 2, 3]
```

`list(dict)` hanya mengambil **key**, bukan pasangan key-value.

```python
print(list({"a": 1, "b": 2}))   # ['a', 'b']
print(list({"a": 1}.items()))   # [('a', 1)]
```

## Konversi ke dict()

`dict()` menerima list pasangan atau argumen bernama.

```python
print(dict([("a", 1), ("b", 2)]))   # {'a': 1, 'b': 2}
print(dict(a=1, b=2))               # {'a': 1, 'b': 2}
```

Key dobel tidak memicu error; nilai terakhir yang dipakai.

```python
print(dict([("a", 1), ("a", 2)]))   # {'a': 2}
```

Pasangan yang panjangnya bukan dua memicu `ValueError`.

```python
dict([("a", 1), ("b", 2, 3)])
# ValueError: dictionary update sequence element #1 has length 3; 2 is required
```

## Karakter dan Kode Angka

`ord()` mengubah karakter menjadi kode Unicode, `chr()` sebaliknya.

```python
print(ord("A"))     # 65
print(chr(65))      # A
print(ord("a") - ord("A"))  # 32
```

## isinstance() dan type()

| Cara | Kegunaan |
| --- | --- |
| `type(x) is int` | cocok persis, tanpa turunan |
| `isinstance(x, int)` | cocok juga untuk turunan |
| `isinstance(x, (int, float))` | cocok salah satu tipe |

```python
print(type(5) is int)               # True
print(isinstance(5, int))           # True
print(isinstance(True, int))        # True, bool turunan int
print(isinstance(3.0, int))         # False
```

## Contoh: Angka dari input

`input()` selalu mengembalikan `str`. Konversi wajib sebelum dihitung.

```python
angka = input("Angka: ")        # "10"
jumlah = int(angka) + 5         # 15
```

Tanpa `int()`, `"10" + 5` memicu `TypeError`.

## Kesalahan yang Sering Terjadi

* **`ValueError: invalid literal for int()`** → string bukan angka bulat. Cek isinya, atau pakai `float()` dulu.
* **`TypeError: can only concatenate str`** → menggabung `str` dan angka dengan `+`. Pakai `str()` atau f-string.
* **Mengira `int()` membulatkan** → `int(3.9)` hasilnya `3`, bukan `4`. Pakai `round()` jika perlu pembulatan.
* **`int("3.5")` gagal** → memang bukan angka bulat. Pakai `int(float(...))`.
* **Hasil float tidak tepat** → `0.1 + 0.2` bukan `0.3`. Pakai `round()` atau `Decimal`.
* **`bool("False")` bernilai `True`** → string tidak kosong. Bandingkan teksnya, jangan pakai `bool()`.
* **Lupa bahwa `input()` menghasilkan `str`** → konversi dulu sebelum hitung.
* **Mengira `list(dict)` memberi pasangan** → itu hanya key. Pakai `.items()`.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
