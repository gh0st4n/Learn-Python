# Basic Syntax Python

**Sintaks dasar Python dibuat bersih dan mudah dibaca, di mana indentasi (spasi) menentukan blok kode, bukan tanda kurung kurawal atau titik koma.**

Berikut panduan singkat mengenai struktur dasar sintaks Python, sesuai dengan dokumentasi resmi di [Python Tutorial](https://docs.python.org/3/tutorial/index.html). Contoh lengkap yang bisa langsung dijalankan ada di [01syntax.py](./01syntax.py).

## Output dan Komentar

* **Menampilkan output.** Gunakan fungsi `print()` untuk mencetak teks atau nilai ke layar.
* **Komentar satu baris.** Awali baris dengan tanda `#` untuk menulis catatan yang akan diabaikan oleh Python.
* **Komentar banyak baris.** Apit teks dengan tiga tanda kutip (`"""` atau `'''`) untuk penjelasan yang lebih panjang.

```python
# Komentar satu baris
print("Halo, Gh0sT4n")

"""
Ini adalah komentar banyak baris.
Python akan mengabaikan semua teks di dalam tanda kutip ini.
"""
```

## Variabel dan Tipe Data

* **Tanpa deklarasi tipe.** Buat variabel cukup dengan memberikan nilai menggunakan tanda `=`.
* **Sensitif huruf besar/kecil (*case-sensitive*).** `umur` dan `Umur` dianggap sebagai dua variabel yang berbeda.
* **Aturan penamaan.** Nama variabel harus diawali dengan huruf atau garis bawah `_` dan tidak boleh menggunakan kata kunci bawaan seperti `if` atau `for`.

```python
nama = "Budi"    # String (teks)
umur = 25        # Integer (bilangan bulat)
tinggi = 179.5   # Float (bilangan desimal)
_siswa = True    # Boolean (True / False)
```

## Indentasi dan Percabangan (*Conditionals*)

* **Spasi sangat penting.** Gunakan **4 spasi** (standar Python) setelah tanda titik dua `:` untuk mengelompokkan blok kode. Spasi yang tidak konsisten akan memicu `IndentationError`.
* **Pengambilan keputusan.** Gunakan `if`, `elif` (*else if*), dan `else` untuk mengatur alur program.

```python
nilai = 85

if nilai >= 90:
    print("Nilai: A")
elif nilai >= 80:
    print("Nilai: B")
else:
    print("Terus Belajar")
```

## Perulangan (*Loops*)

* **Perulangan `for`.** Digunakan untuk mengulang item di dalam urutan seperti *list* atau rentang angka.
* **Perulangan `while`.** Mengulang blok kode selama kondisi tertentu masih bernilai `True`.

```python
# For loop
buah = ["Apel", "Anggur", "Semangka"]
for i in buah:
    print(i)

# While loop
count = 0
while count < 3:
    print(count)
    count += 1
```

## Fungsi (*Functions*)

* **Kode yang dapat digunakan ulang.** Buat fungsi menggunakan kata kunci `def`, tanda kurung `()`, dan titik dua `:`.
* **Mengembalikan nilai.** Gunakan `return` untuk mengirimkan hasil kembali ke pemanggil fungsi.

```python
def sapa(user):
    return f"Halo {user}!"

pesan = sapa("Lisna")
print(pesan)
```

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
