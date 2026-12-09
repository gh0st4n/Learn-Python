# Variable Python

Variabel di Python adalah wadah untuk menyimpan nilai data, dan dibuat secara otomatis begitu Anda memberikan nilai kepadanya menggunakan tanda `=`.

Contoh lengkap yang bisa langsung dijalankan ada di [02variable.py](./02variable.py).

## Cara Membuat dan Mengubah Variabel

* **Tanpa deklarasi tipe.** Anda tidak perlu menulis tipe data sebelum nama variabel. Python mengenalinya secara otomatis (*dynamically typed*).
* **Nilai bisa diubah.** Anda bisa menimpa isi variabel kapan saja, bahkan dengan tipe data yang berbeda.

```python
x = 10           # `x` bertipe integer (angka)
x = "Sepuluh"    # Sekarang `x` berubah menjadi string (teks)
print(x)         # Output: Sepuluh
```

## Memberi Nilai ke Banyak Variabel Sekaligus

* **Banyak nilai.** Pisahkan nama variabel dan nilainya dengan tanda koma.
* **Satu nilai sama.** Gunakan tanda `=` berantai untuk memberikan nilai yang sama ke beberapa variabel.

```python
# Banyak nilai sekaligus
kota, provinsi, kode_pos = "Takengon", "Aceh", 24519

# Satu nilai untuk semua
a = b = c = 10
```

## Aturan Penamaan Variabel

* **Karakter yang diizinkan.** Hanya boleh berisi huruf (`a-z`, `A-Z`), angka (`0-9`), dan garis bawah (`_`).
* **Awalan nama.** Wajib diawali dengan huruf atau garis bawah `_`, tidak boleh diawali dengan angka.
* **Sensitif huruf besar/kecil (*case-sensitive*).** `nama`, `Nama`, dan `NAMA` dianggap sebagai tiga variabel yang berbeda.
* **Bukan kata kunci (*keyword*).** Tidak boleh memakai kata bawaan Python seperti `if`, `for`, `class`, atau `True`.

```python
# Penamaan yang BENAR
nama_lengkap = "Andi"
_umur = 20
nilai2 = 95

# Penamaan yang SALAH (akan memicu SyntaxError)
# 2nilai = 95              (diawali angka)
# nama-lengkap = "Andi"    (memakai tanda hubung)
# nama lengkap = "Andi"    (memakai spasi)
```

## Gaya Penulisan (*Naming Convention*)

* **Snake Case (standar Python).** Untuk variabel lebih dari satu kata, gunakan huruf kecil semua dan pisahkan dengan garis bawah, seperti `total_harga` atau `jumlah_barang`.
* **Konstanta.** Jika nilai variabel tidak dimaksudkan untuk diubah, tulis dengan huruf kapital semua, misalnya `PI = 3.14` atau `MAX_USER = 100`.

## Mengecek Tipe Data Variabel

* **Fungsi `type()`.** Gunakan fungsi ini untuk memastikan jenis data yang tersimpan di dalam variabel.

```python
harga = 15000
print(type(harga))  # Output: <class 'int'>
```

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
