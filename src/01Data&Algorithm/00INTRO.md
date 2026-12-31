# Data Structures and Algorithms

**Struktur data** adalah cara menyimpan dan mengatur data agar mudah dipakai. **Algoritma** adalah urutan langkah yang jelas untuk menyelesaikan masalah.

Contoh sederhana:

* Menyimpan daftar nama dalam `list` adalah struktur data.
* Mencari nama tertentu satu per satu adalah algoritma.

Mempelajari keduanya membuat program lebih cepat dan hemat memori.

## Kenapa Belajar Keduanya?

| Manfaat | Penjelasan singkat |
| --- | --- |
| Program lebih cepat | Langkah yang salah bisa membuat program sangat lambat |
| Hemat memori | Data disimpan dengan cara yang tepat |
| Mudah dirawat | Kode jelas dan mudah diubah |
| Dasar topik lain | Dipakai di database, AI, keamanan, dan pengembangan web |
| Persiapan wawancara kerja | Struktur data dan algoritma sering ditanyakan |

## Struktur Data yang Sudah Dipakai

Di bagian Basic, kamu sudah belajar empat struktur utama:

| Struktur data | Ciri utama | Contoh isi |
| --- | --- | --- |
| `list` | Berurutan, bisa berubah, boleh ada data sama | daftar nilai |
| `tuple` | Berurutan, tidak bisa berubah | koordinat `(x, y)` |
| `set` | Unik, tanpa urutan | daftar kota tanpa dobel |
| `dict` | Pasangan kunci dan nilai | data siswa |

Setiap struktur punya kelebihan dan kekurangan. Tidak ada satu struktur yang paling baik untuk semua masalah.

## Memilih Struktur yang Tepat

| Kebutuhan | Struktur yang cocok |
| --- | --- |
| Urutan data penting | `list` atau `tuple` |
| Cari data berdasarkan nama atau kunci | `dict` |
| Hapus data yang sama | `set` |
| Data tidak boleh berubah | `tuple` atau `frozenset` |
| Data harus berurutan dan bisa diubah | `list` |

Contoh: mencari nama dalam `dict` biasanya lebih cepat daripada mencari dalam `list`, karena `dict` langsung menuju kunci yang dicari.

## Dua Cara Menilai Algoritma

Algoritma dinilai dari dua hal:

1. **Kompleksitas waktu** — berapa lama program berjalan saat data makin banyak.
2. **Kompleksitas ruang** — berapa banyak memori yang dipakai.

Penilaian ini memakai notasi **Big O**. Big O menunjukkan perubahan kecepatan saat jumlah data bertambah.

| Notasi | Arti | Contoh |
| --- | --- | --- |
| `O(1)` | Selalu cepat, tidak tergantung jumlah data | mengambil item pertama dari list |
| `O(log n)` | Cepat, langkah berkurang setengah tiap kali | pencarian biner pada data urut |
| `O(n)` | Langkah sebanding dengan jumlah data | mencari nama dalam list |
| `O(n²)` | Lambat untuk data besar | dua loop bersarang untuk semua pasangan |

> Big O bukan waktu dalam detik. Big O adalah pola pertambahan langkah.

## Contoh Kecil: Mencari di List

```python
def cari_nama(daftar, target):
    """Cari target. Kembalikan indeks, atau -1 jika tidak ada."""
    for indeks, nama in enumerate(daftar):
        if nama == target:
            return indeks
    return -1


nama = ["Andi", "Budi", "Citra"]
print(cari_nama(nama, "Budi"))   # 1
print(cari_nama(nama, "Dedi"))   # -1
```

Pencarian di atas memeriksa data satu per satu. Jika data ada 10.000 item, langkahnya bisa sampai 10.000 kali. Itu disebut `O(n)`.

## Struktur Data dan Algoritma Saling Terkait

Struktur data yang tepat membuat algoritma lebih sederhana.

```python
# Lambat untuk data besar: cari dalam list
if "Andi" in daftar_nama:
    print("ada")


# Cepat: cari dalam set
nama_unik = set(daftar_nama)
if "Andi" in nama_unik:
    print("ada")
```

Data dan langkah harus dipilih bersama.

## Peta Materi Bagian Ini

Materi setelah pengantar ini:

* [Arrays and Linked Lists](./01Arrays_and_Linked-lists.md) — array, linked list, dan cara kerjanya.
* [Modules INDEX](./Next/01Modules/00INDEX.md) — daftar isi modul.
  * [Built-in Modules](./Next/01Modules/built-in/built-in.md) — modul bawaan Python.
  * [Custom Modules](./Next/01Modules/custom/custom.md) — modul buatan sendiri.
* [Error Handling](./Next/02ErrorHandling.md) — penanganan error lanjutan.

## Prasyarat

Sebelum lanjut, pastikan materi Basic ini sudah dikuasai:

* [Lists](../00Basic/08list.md) — indeks, slicing, dan metode list.
* [Dictionaries](../00Basic/11Dict.md) — kunci, nilai, dan `get`.
* [Functions](../00Basic/13Functions.md) — fungsi, parameter, dan `return`.
* [Exceptions](../00Basic/14exceptions.md) — `try` dan `except`.

## Kesalahan yang Sering Terjadi

* **Menghafal nama struktur data saja** → latih juga kapan struktur itu dipakai.
* **Mengira Big O adalah waktu dalam detik** → Big O adalah pola pertambahan langkah.
* **Memakai `list` untuk mencari kunci** → untuk pencarian berdasarkan kunci, `dict` biasanya lebih tepat.
* **Langsung menulis kode tanpa rencana** → tulis langkahnya dulu dalam bahasa sehari-hari.
* **Menguji hanya dengan data kecil** → coba juga data kosong dan data besar.
* **Mengabaikan data kosong** → pencarian pada list kosong harus tetap berjalan benar.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
