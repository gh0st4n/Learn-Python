# Operator Python

**Operator** adalah simbol khusus yang digunakan untuk melakukan operasi terhadap nilai atau variabel — misalnya menjumlahkan angka, membandingkan dua nilai, atau menggabungkan kondisi.

Contoh lengkap yang bisa langsung dijalankan ada di [03operator.py](./03operator.py).

## Ringkasan Jenis Operator

| Jenis | Fungsi Singkat |
| --- | --- |
| Aritmetika | Hitungan matematika |
| Assignment | Mengisi/mengubah nilai variabel |
| Perbandingan | Membandingkan dua nilai |
| Logika | Menggabungkan kondisi boolean |
| Identitas | Mengecek objek yang sama |
| Keanggotaan | Mengecek isi sebuah urutan |
| Bitwise | Operasi pada level bit biner |

## Operator Aritmetika (*Arithmetic Operator*)

Operator untuk perhitungan matematika dasar.

| Operator | Nama | Contoh | Hasil |
| --- | --- | --- | --- |
| `+` | Penjumlahan | `10 + 3` | `13` |
| `-` | Pengurangan | `10 - 3` | `7` |
| `*` | Perkalian | `10 * 3` | `30` |
| `/` | Pembagian | `10 / 3` | `3.3333333333333335` |
| `//` | Pembagian bulat (*floor*) | `10 // 3` | `3` |
| `%` | Sisa bagi (*modulo*) | `10 % 3` | `1` |
| `**` | Perpangkatan | `10 ** 3` | `1000` |

```python
a = 10
b = 3

print(a + b)   # 13
print(a - b)   # 7
print(a * b)   # 30
print(a / b)   # 3.3333333333333335 (hasil bagi selalu float)
print(a // b)  # 3   (dibulatkan ke bawah)
print(a % b)   # 1   (sisa bagi)
print(a ** b)  # 1000 (10 pangkat 3)
```

## Operator Assignment (*Assignment Operator*)

Digunakan untuk mengisi nilai ke variabel, sekaligus mempersingkat operasi terhadap nilai lama.

| Operator | Contoh | Sama dengan |
| --- | --- | --- |
| `=` | `x = 5` | `x = 5` |
| `+=` | `x += 5` | `x = x + 5` |
| `-=` | `x -= 5` | `x = x - 5` |
| `*=` | `x *= 5` | `x = x * 5` |
| `/=` | `x /= 5` | `x = x / 5` |
| `//=` | `x //= 5` | `x = x // 5` |
| `%=` | `x %= 5` | `x = x % 5` |
| `**=` | `x **= 5` | `x = x ** 5` |

```python
x = 10
x += 5    # x sekarang 15
x -= 3    # 12
x *= 2    # 24
x //= 5   # 4   (pembagian bulat)
x **= 2   # 16
print(x)  # 16
```

## Operator Perbandingan (*Comparison Operator*)

Membandingkan dua nilai dan selalu menghasilkan `True` atau `False`.

| Operator | Arti | Contoh | Hasil |
| --- | --- | --- | --- |
| `==` | Sama dengan | `5 == 5` | `True` |
| `!=` | Tidak sama dengan | `5 != 3` | `True` |
| `>` | Lebih besar | `5 > 3` | `True` |
| `<` | Lebih kecil | `5 < 3` | `False` |
| `>=` | Lebih besar atau sama | `5 >= 5` | `True` |
| `<=` | Lebih kecil atau sama | `5 <= 3` | `False` |

```python
nilai = 80

print(nilai == 80)   # True
print(nilai != 80)   # False
print(nilai > 75)    # True
print(nilai < 75)    # False
print(nilai >= 80)   # True
print(nilai <= 79)   # False
```

## Operator Logika (*Logical Operator*)

Menggabungkan beberapa kondisi. Hasilnya `True` atau `False`.

| Operator | Arti | Contoh | Hasil |
| --- | --- | --- | --- |
| `and` | Benar jika **keduanya** benar | `True and False` | `False` |
| `or` | Benar jika **salah satu** benar | `True or False` | `True` |
| `not` | Membalik nilai | `not True` | `False` |

```python
umur = 20
punya_ktp = True

print(umur >= 17 and punya_ktp)   # True
print(umur < 17 or punya_ktp)     # True
print(not punya_ktp)              # False
```

## Operator Identitas (*Identity Operator*)

Mengecek apakah dua variabel menunjuk ke **objek yang sama** di memori, bukan sekadar nilainya sama.

| Operator | Arti |
| --- | --- |
| `is` | `True` jika kedua variabel adalah objek yang sama |
| `is not` | `True` jika keduanya bukan objek yang sama |

```python
a = [1, 2, 3]
b = [1, 2, 3]
c = a

print(a == b)    # True  (isinya sama)
print(a is b)    # False (objek berbeda)
print(a is c)    # True  (c menunjuk objek yang sama dengan a)
print(a is not b)  # True
```

> **Catatan:** gunakan `==` untuk membandingkan nilai, dan `is` untuk membandingkan objek (paling aman untuk `None`, `True`, dan `False`).

## Operator Keanggotaan (*Membership Operator*)

Mengecek apakah sebuah nilai ada di dalam urutan (*string*, *list*, *tuple*, *set*, *dict*).

| Operator | Arti |
| --- | --- |
| `in` | `True` jika nilai ditemukan |
| `not in` | `True` jika nilai tidak ditemukan |

```python
buah = ["Apel", "Anggur", "Semangka"]

print("Apel" in buah)      # True
print("Mangga" in buah)    # False
print("Mangga" not in buah)  # True

print("ngg" in "Anggur")   # True (substring di dalam string)
```

## Operator Bitwise (*Bitwise Operator*)

Bekerja pada representasi biner (bit) dari bilangan bulat.

| Operator | Nama | Contoh | Hasil |
| --- | --- | --- | --- |
| `&` | AND bitwise | `6 & 3` | `2` |
| `\|` | OR bitwise | `6 \| 3` | `7` |
| `^` | XOR bitwise | `6 ^ 3` | `5` |
| `~` | NOT bitwise | `~6` | `-7` |
| `<<` | Geser kiri | `6 << 1` | `12` |
| `>>` | Geser kanan | `6 >> 1` | `3` |

```python
# 6 = 110 (biner)
# 3 = 011 (biner)

print(6 & 3)    # 2  -> 010
print(6 | 3)    # 7  -> 111
print(6 ^ 3)    # 5  -> 101
print(~6)       # -7 -> -(6 + 1)
print(6 << 1)   # 12 -> 1100 (kali 2)
print(6 >> 1)   # 3  -> 011  (bagi 2)
```

## Urutan Prioritas Operator

Apabila dalam satu ekspresi ada beberapa operator, Python mengerjakannya sesuai prioritas (dari tertinggi ke terendah):

1. `**`
2. `~`, `+x`, `-x` (unary)
3. `*`, `/`, `//`, `%`
4. `+`, `-`
5. `<<`, `>>`
6. `&`
7. `^`
8. `|`
9. `==`, `!=`, `>`, `<`, `>=`, `<=`, `is`, `is not`, `in`, `not in`
10. `not`
11. `and`
12. `or`

Gunakan tanda kurung `()` untuk memaksa urutan yang diinginkan agar kode lebih mudah dibaca.

```python
print(2 + 3 * 4)        # 14 (perkalian dulu)
print((2 + 3) * 4)      # 20 (kurung dulu)
print(True or False and False)  # True (and dievaluasi lebih dulu)
```

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
