# Paradigms

**Paradigma pemrograman** adalah gaya atau cara berpikir dalam menyusun program. Paradigma menentukan bagaimana data dan fungsi diatur, serta bagaimana masalah dipecah.

Python mendukung beberapa paradigma sekaligus. Kita bisa memilih satu, atau menggabungkannya dalam satu proyek.

Contoh lengkap yang bisa langsung dijalankan ada di [Paradigms.py](./Paradigms.py).

## Tiga Paradigma Utama

| Paradigma | Inti | Kata kunci |
| --- | --- | --- |
| **Prosedural / imperatif** | Program berisi urutan perintah yang mengubah state | `for`, `if`, variabel |
| **Fungsional** | Program disusun dari fungsi murni, data tidak diubah | `map`, `filter`, `reduce`, lambda |
| **Berorientasi objek (OOP)** | Data dan perilaku dikemas dalam objek | `class`, method, inheritance |

## Prosedural / Imperatif

Program ditulis sebagai langkah-langkah berurutan. Fokusnya "bagaimana" menyelesaikan masalah: mulai dari langkah pertama sampai hasil akhir.

```python
belanjaan = [("apel", 10_000, 3), ("jeruk", 8_000, 2)]


def total_prosedural(items, persen_diskon=0):
    subtotal = 0
    for nama, harga, jumlah in items:
        subtotal += harga * jumlah          # state berubah tiap loop
    diskon = subtotal * persen_diskon / 100
    return subtotal - diskon


print(total_prosedural(belanjaan))          # 46000
print(total_prosedural(belanjaan, 10))      # 41400.0
```

| Kelebihan | Kekurangan |
| --- | --- |
| Mudah dipahami untuk alur sederhana | State tersebar jika program besar |
| Langsung, tanpa abstraksi | Sulit menguji bagian kecil |
| Cocok untuk skrip | Variabel bisa berubah di banyak tempat |

## Fungsional

Program disusun dari **fungsi murni**: fungsi yang hasilnya hanya tergantung argumen dan tidak mengubah data luar.

```python
def total_baris(item):
    _, harga, jumlah = item
    return harga * jumlah


def total_fungsional(items, persen_diskon=0):
    subtotal = sum(map(total_baris, items))
    return subtotal - subtotal * persen_diskon / 100


print(total_fungsional(belanjaan))          # 46000
print(total_fungsional(belanjaan, 10))      # 41400.0
```

| Alat fungsional | Kegunaan |
| --- | --- |
| Fungsi murni | Input sama selalu memberi output sama |
| `map`, `filter`, `reduce` | Olah data tanpa loop manual |
| List comprehension | Membuat list baru tanpa mengubah aslinya |
| Lambda | Fungsi kecil sekali pakai |
| Tuple / `frozenset` | Data yang tidak berubah |
| Composition | Gabung fungsi kecil jadi fungsi besar |

```python
# Fungsi murni mudah diuji: input sama -> output sama
print(total_baris(("apel", 10_000, 3)))     # 30000
print(total_baris(("apel", 10_000, 3)))     # 30000

# Higher-order function: fungsi menerima/mengembalikan fungsi
buat_diskon = lambda persen: lambda harga: harga * (100 - persen) / 100
diskon_10 = buat_diskon(10)
print(diskon_10(10_000))                    # 9000.0
```

| Kelebihan | Kekurangan |
| --- | --- |
| Mudah diuji dan diprediksi | Banyak data kecil bisa boros jika terus menyalin |
| Sedikit bug karena state diam | Kurang alami untuk program dengan banyak keadaan (UI, game) |
| Mudah diparalelkan | Kosakata baru: murni, efek samping, higher-order |

## Berorientasi Objek (OOP)

Program disusun dari objek. Setiap objek menyimpan data dan perilaku bersama.

```python
class Barang:
    def __init__(self, nama, harga, jumlah):
        self.nama = nama
        self.harga = harga
        self.jumlah = jumlah

    @property
    def subtotal(self):
        return self.harga * self.jumlah


class Keranjang:
    def __init__(self, persen_diskon=0):
        self._items = []
        self.persen_diskon = persen_diskon

    def tambah(self, barang):
        self._items.append(barang)
        return self

    @property
    def subtotal(self):
        return sum(b.subtotal for b in self._items)

    @property
    def total(self):
        return self.subtotal * (100 - self.persen_diskon) / 100
```

| Kelebihan | Kekurangan |
| --- | --- |
| Data dan aturan menyatu | Bisa berlebihan untuk program kecil |
| Mudah dikembangkan (inheritance, polymorphism) | Struktur class bisa rumit |
| Cocok untuk aplikasi besar | Perlu banyak rancangan awal |

Materi OOP lengkap ada di [02OOP](../02OOP/OOP.md).

## Masalah Sama, Tiga Gaya

Ketiga paradigma menyelesaikan masalah yang sama:

```text
total_prosedural(belanjaan, 10)    -> 54900.0
total_fungsional(belanjaan, 10)    -> 54900.0
keranjang.total                    -> 54900.0
```

Hasilnya sama. Bedanya cara berpikir dan kerapian untuk perubahan berikutnya.

| Aspek | Prosedural | Fungsional | OOP |
| --- | --- | --- | --- |
| Yang diutamakan | Urutan langkah | Fungsi murni | Objek |
| State | Variabel yang berubah | Dihindari | Disimpan di objek |
| Cara memperbesar program | Tambah langkah | Gabung fungsi | Tambah class/method |
| Cocok untuk | Skrip, tool kecil | Olah data, pipeline | Aplikasi, game, manajemen state |

## Menggabungkan Paradigma

Di Python, satu proyek boleh memakai ketiganya. Contoh wajar:

* **OOP** untuk struktur data (`Toko`, `Keranjang`).
* **Fungsional** untuk mengolah data (`sum` dengan generator, list comprehension).
* **Prosedural** untuk alur utama program (`if`, `while`, urutan langkah).

```python
class Toko:
    def __init__(self):
        self.barang = []

    def tambah(self, nama, harga, jumlah):
        self.barang.append({"nama": nama, "harga": harga, "jumlah": jumlah})
        return self

    def laporan(self, persen_diskon=0):
        subtotal = sum(item["harga"] * item["jumlah"] for item in self.barang)
        mahal = [item["nama"] for item in self.barang if item["harga"] >= 10_000]
        total = subtotal * (100 - persen_diskon) / 100
        return {"subtotal": subtotal, "total": total, "barang_mahal": mahal}
```

## Lain-lain

| Paradigma | Singkat |
| --- | --- |
| Imperatif | Program = perintah yang mengubah mesin/state (termasuk prosedural) |
| Deklaratif | Program = "apa" yang diinginkan, bukan "bagaimana" (SQL, HTML) |
| Event-driven | Program bereaksi pada kejadian (klik, pesan) |
| Asinkron | Program tidak menunggu satu tugas selesai (async/await) |

Paradigma-paradigma ini juga bisa dipakai di Python, tergantung library yang dipakai.

## Memilih Paradigma

| Kebutuhan | Pilihan |
| --- | --- |
| Skrip kecil sekali jalan | Prosedural |
| Mengolah data atau list/dict | Fungsional + comprehension |
| Program dengan banyak state dan aturan | OOP |
| Aplikasi besar | Gabungan: OOP + fungsional + prosedural |
| Pipeline data | Fungsional (generator, map, filter) |

## Kesalahan yang Sering Terjadi

* **Memaksa satu paradigma untuk semua hal** → kode jadi aneh. Python membolehkan campuran yang wajar.
* **Mengira OOP selalu lebih baik** → program 30 baris tidak perlu lima class.
* **Mengira "fungsional" berarti tanpa OOP** → fungsi murni bisa dipakai di dalam class atau di samping class.
* **Memakai lambda dan `map` berlebihan** → list comprehension atau loop biasa sering lebih jelas.
* **Menganggap `reduce` wajib untuk semua olah data** → `sum` dan comprehension lebih jelas untuk kebanyakan kasus.
* **Menamai paradigma sebagai kepribadian programmer** → fokus pada masalah yang diselesaikan, bukan labelnya.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
