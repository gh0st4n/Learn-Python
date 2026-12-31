# Arrays and Linked Lists

**Array** menyimpan elemen berurutan di memori yang bersebelahan. Karena berurutan, posisi elemen bisa dihitung langsung dari indeksnya.

**Linked list** menyimpan elemen sebagai rantai node. Setiap node berisi satu nilai dan satu penunjuk (*reference*) ke node berikutnya. Node tidak harus bersebelahan di memori.

Contoh lengkap yang bisa langsung dijalankan ada di [01Arrays_and_Linked-lists.py](./01Arrays_and_Linked-lists.py).

## Array: Cara Kerja

Bayangkan array sebagai deretan kotak yang menempel tanpa celah:

```text
Indeks :   0     1     2     3
Isi    : [10]  [20]  [30]  [40]
Alamat : 100   104   108   112   (tiap elemen 4 byte)
```

Alamat elemen ke-`i` dihitung dengan rumus:

```text
alamat_awal + i * ukuran_satu_elemen
```

Hasilnya: akses berdasarkan indeks selalu cepat, yaitu `O(1)`. Komputer langsung lompat ke posisi itu tanpa memeriksa elemen sebelumnya.

Kekurangannya: menyisipkan atau menghapus elemen di tengah memaksa semua elemen sesudahnya bergeser. Itu `O(n)`.

## Array di Python

Python tidak punya array statis seperti bahasa lain. Ada dua pilihan:

| Pilihan | Cocok untuk |
| --- | --- |
| `list` | Data campuran, ukuran bebas berubah, dipakai sehari-hari |
| `array` (modul `array`) | Semua elemen satu tipe, lebih hemat memori |

`list` adalah array of references: deretannya menyimpan penunjuk ke objek, bukan objek itu sendiri. Ukurannya bisa tumbuh dan menyusut sendiri.

```python
from array import array

angka_list = [10, 20, 30]              # tipe boleh campur
angka_array = array("i", [10, 20, 30]) # "i" = int

print(angka_list[1])                   # 20, O(1)
print(angka_array[1])                  # 20, O(1)
print(type(angka_array))               # <class 'array.array'>
```

False `array("i", [1, "x"])` memicu `TypeError`. Setiap array punya `typecode` (huruf tipe) dan `itemsize` (ukuran satu elemen dalam byte).

| Typecode | Tipe | Catatan |
| --- | --- | --- |
| `"b"` | signed char | int kecil |
| `"i"` | signed int | int |
| `"l"` | signed long | int besar |
| `"f"` | float | float biasa |
| `"d"` | double | float presisi ganda |

## Operasi pada Array/List

| Operasi | Cara | Kompleksitas |
| --- | --- | --- |
| Baca/simpan berdasarkan indeks | `data[2]`, `data[2] = 9` | `O(1)` |
| Tambah di akhir | `append(x)` | `O(1)` rata-rata |
| Sisip di tengah | `insert(pos, x)` | `O(n)` — geser elemen |
| Hapus di akhir | `pop()` | `O(1)` |
| Hapus di tengah | `pop(pos)` / `del data[pos]` | `O(n)` — geser elemen |
| Cari nilai | `x in data`, `index(x)` | `O(n)` — periksa satu-satu |

Kuncinya: array cepat untuk **akses acak** berdasarkan indeks, lambat untuk **sisip/hapus di tengah**.

## Linked List: Cara Kerja

Linked list adalah rantai node. Setiap node tahu nilai sendiri dan node berikutnya.

```text
HEAD
 │
 ▼
[10 | •]──▶ [20 | •]──▶ [30 | None]
```

Node terakhir menunjuk ke `None` sebagai tanda selesai.

Tidak ada urutan alamat. Untuk mencapai node ke-3, program harus berjalan dari `HEAD` melewati node 1 dan 2. Itu `O(n)`.

Tambah di depan justru cepat: buat node baru, arahkan ke `HEAD` lama, jadikan dia `HEAD` baru. Itu `O(1)`, tanpa menggeser apa pun.

## Membuat Node di Python

Kelas `Node` hanya butuh dua atribut:

```python
class Node:
    """Satu node: satu nilai dan penunjuk ke node berikutnya."""

    def __init__(self, nilai):
        self.nilai = nilai
        self.berikutnya = None


a = Node(10)
b = Node(20)
a.berikutnya = b

print(a.nilai)            # 10
print(a.berikutnya.nilai) # 20
print(b.berikutnya)       # None
```

## Operasi pada Singly Linked List

Kelas `SinglyLinkedList` menyimpan satu penunjuk penting: `head`.

| Operasi | Cara | Kompleksitas |
| --- | --- | --- |
| Tambah di depan | `prepend(x)` | `O(1)` |
| Tambah di akhir | `append(x)` | `O(n)` — jalan sampai ujung |
| Sisip di posisi `i` | `insert_at(i, x)` | `O(n)` — jalan ke posisi itu |
| Hapus nilai | `delete(x)` | `O(n)` |
| Cari nilai | `search(x)` / `x in ll` | `O(n)` |
| Baca indeks ke-`i` | — | `O(n)` — jalan dari `head` |
| Panjang | disimpan sebagai hitungan | `O(1)` |

Contoh pemakaian:

```python
angka = SinglyLinkedList()
angka.append(10)
angka.append(20)
angka.prepend(5)
angka.insert_at(1, 7)

print(angka.to_list())   # [5, 7, 10, 20]
print(len(angka))        # 4
print(30 in angka)       # False

angka.delete(7)
print(angka.to_list())   # [5, 10, 20]

angka.reverse()
print(angka.to_list())   # [20, 10, 5]
```

**Membalik linked list** (`reverse`) dilakukan tanpa membuat list baru. Tiga penunjuk digeser satu per satu: `sebelumnya`, `sekarang`, `berikutnya`. Hasilnya `O(n)` waktu dan `O(1)` memori tambahan.

## Array vs. Linked List

| Aspek | Array (`list`) | Linked List |
| --- | --- | --- |
| Penyimpanan | Bersebelahan di memori | Node tersebar, terhubung penunjuk |
| Akses indeks | `O(1)` — hitung langsung | `O(n)` — jalan dari head |
| Tambah di depan | `O(n)` — geser semua | `O(1)` — ubah head |
| Tambah di akhir | `O(1)` rata-rata (`append`) | `O(n)` tanpa tail |
| Sisip/hapus di tengah | `O(n)` — geser elemen | `O(n)` cari posisi, lalu `O(1)` ubah penunjuk |
| Memori per elemen | Kecil, tanpa penunjuk ekstra | Lebih besar (nilai + penunjuk) |
| Ukuran saat dibuat | Bisa tetap (di bahasa lain) / dinamis di Python | Selalu dinamis |

## Kapan Pakai yang Mana?

| Kebutuhan | Pilih |
| --- | --- |
| Baca data berdasarkan indeks, sering | Array/list |
| Ukuran data tetap dan elemen satu tipe | `array` modul `array` |
| Sering tambah/hapus di depan | Linked list |
| Urutan data sering berubah, ukuran bebas | Linked list |
| Cari nilai berdasarkan kunci/pencarian cepat | `dict` (bukan keduanya) |

Di Python sehari-hari, `list` menang untuk hampir semua kasus. Linked list tetap penting untuk dipelajari karena cara berpikirnya menjadi dasar struktur lain seperti stack, queue, dan graf.

## Kesalahan yang Sering Terjadi

* **Mengira `list` Python sama dengan array statis** → `list` dinamis dan bisa berisi tipe campuran. Untuk satu tipe, pakai modul `array`.
* **Mengira akses indeks linked list itu `O(1)`** → harus jalan dari `head`, jadi `O(n)`.
* **Lupa menghubungkan node baru saat sisip** → tetapkan `baru.berikutnya` dulu, baru ubah penunjuk sebelumnya. Jika urutan dibalik, sisa rantai hilang.
* **Menghapus head tanpa memindahkan head** → `head` harus menjadi `head.berikutnya`, bukan `None`.
* **Mengira `append` linked list itu `O(1)`** → tanpa penunjuk `tail`, harus jalan ke ujung: `O(n)`.
* **`TypeError` pada `array("i", ...)`** → semua elemen `array` harus satu tipe sesuai typecode.
* **Siklus (loop tak berujung)** → jika sebuah node menunjuk kembali ke node sebelumnya, penelusuran tidak pernah berhenti.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
