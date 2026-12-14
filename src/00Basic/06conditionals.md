# Conditionals (Percabangan)

**Conditional** adalah cara program memilih jalur kode berdasarkan suatu kondisi. Di Python, percabangan memakai `if`, `elif`, dan `else`, ditambah `match`/`case` untuk memilih banyak kemungkinan nilai.

Python **tidak** memakai tanda kurung kurawal `{}` seperti C atau Java. Blok kode ditentukan oleh **indentasi** (spasi di awal baris), biasanya 4 spasi.

Contoh lengkap yang bisa langsung dijalankan ada di [06conditionals.py](./06conditionals.py).

## Bentuk Umum

```python
if kondisi:
    # jalan jika kondisi True
elif kondisi_lain:
    # jalan jika kondisi pertama False dan ini True
else:
    # jalan jika semua kondisi False
```

| Bagian | Wajib? | Kegunaan |
| --- | --- | --- |
| `if` | Ya | Kondisi pertama yang dicek |
| `elif` | Tidak | Kondisi tambahan, boleh banyak |
| `else` | Tidak | Jalan jika semua kondisi `False` |

```python
nilai = 85

if nilai >= 90:
    print("Nilai: A")
elif nilai >= 80:
    print("Nilai: B")
else:
    print("Terus Belajar")
# Nilai: B
```

Python mengecek dari atas ke bawah dan **berhenti** di cabang pertama yang `True`. Jadi urutan kondisi penting.

## Kondisi Bernilai True atau False

`if` menerima nilai apa pun, lalu menganggapnya *truthy* atau *falsy*.

| Falsy (dianggap `False`) | Truthy (dianggap `True`) |
| --- | --- |
| `False`, `None` | `True` |
| `0`, `0.0`, `0j` | angka selain nol |
| `""` (string kosong) | string berisi teks |
| `[]`, `()`, `{}`, `set()` | list/dict/set yang ada isinya |

```python
nama = ""

if nama:
    print("Halo", nama)
else:
    print("Nama masih kosong")
# Nama masih kosong
```

Jadi `if nama:` sama artinya dengan `if nama != "":`, tetapi lebih ringkas. Untuk membandingkan `None`, pakai `is None`.

## Operator Perbandingan dan Logika

| Operator | Arti |
| --- | --- |
| `==` | sama dengan |
| `!=` | tidak sama dengan |
| `>`, `<`, `>=`, `<=` | lebih besar / kecil |
| `and` | dua kondisi harus `True` |
| `or` | salah satu `True` sudah cukup |
| `not` | membalik nilai |

```python
umur = 20
punya_ktp = True

if umur >= 17 and punya_ktp:
    print("Boleh masuk")
```

Python mendukung **chained comparison**, yaitu penulisan `a < b < c` yang artinya `a < b and b < c`.

```python
nilai = 85
print(0 <= nilai <= 100)    # True
```

## Percabangan Bersarang (Nested)

`if` bisa ditulis di dalam `if`. Setiap tingkat menambah satu indentasi.

```python
umur = 20
punya_ktp = False

if umur >= 17:
    if punya_ktp:
        print("Boleh masuk")
    else:
        print("Buat KTP dulu")
else:
    print("Belum cukup umur")
# Buat KTP dulu
```

Nested terlalu dalam membuat kode sulit dibaca. Gabungkan dengan `and` atau pakai `elif` jika memungkinkan.

## Ternary (If Satu Baris)

Untuk memilih satu dari dua nilai, tulis dalam satu baris.

```python
umur = 20
status = "dewasa" if umur >= 18 else "anak-anak"
print(status)    # dewasa
```

Bentuk umum: `nilai_jika_true if kondisi else nilai_jika_false`.

## `match` / `case` (Python 3.10+)

`match` membandingkan satu nilai dengan banyak pola. Ini pengganti `if`/`elif` yang panjang.

```python
perintah = "start"

match perintah:
    case "start":
        print("Menjalankan...")
    case "stop":
        print("Berhenti.")
    case "help" | "bantuan":
        print("Bantuan:")
    case _:
        print("Perintah tidak dikenal")
# Menjalankan...
```

| Pola | Arti |
| --- | --- |
| `case "start":` | nilai sama dengan `"start"` |
| `case "help" \| "bantuan":` | salah satu dari dua nilai |
| `case _:` | semua nilai lain (mirip `else`) |
| `case [x, y]:` | list berisi dua item |
| `case {"nama": nama}:` | dict yang punya kunci `nama` |
| `case str() as teks:` | nilai bertipe string |

`case _` harus ditulis paling akhir.

## `pass`

`pass` adalah perintah kosong, dipakai sebagai isi blok yang belum ditulis. Tanpa `pass`, blok kosong memicu `IndentationError`.

```python
if True:
    pass    # nanti diisi
```

## Kesalahan yang Sering Terjadi

* **`IndentationError`** → blok `if` kosong atau spasi tidak konsisten. Pakai 4 spasi dan jangan campur tab dengan spasi.
* **`SyntaxError` karena lupa titik dua** → setiap `if`, `elif`, `else`, `for`, `while`, `def` harus diakhiri `:`.
* **Memakai `=` bukan `==`** → `if x = 5:` error. Perbandingan memakai `==`.
* **`elif` ditulis setelah `else`** → `else` harus paling akhir.
* **Urutan kondisi salah** → `if nilai >= 60` sebelum `if nilai >= 90` membuat cabang A tidak pernah jalan. Cek kondisi paling ketat lebih dulu.
* **Mengira string kosong itu `True`** → `""` dan `[]` dianggap `False`.
* **Memakai `is` untuk membandingkan angka atau string** → `is` untuk identitas objek. Pakai `==`, dan `is None` hanya untuk `None`.
* **`match` tidak jalan** → `match` butuh Python 3.10 atau lebih baru.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
