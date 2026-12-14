# Dictionaries

**Dictionary** (`dict`) adalah kumpulan pasangan **key: value**. Setiap key harus unik dan *hashable*; value boleh tipe apa saja. Dictionary dipakai untuk data yang perlu dicari lewat nama, bukan lewat nomor indeks.

Sejak Python 3.7, urutan item di dictionary mengikuti urutan saat dimasukkan.

Contoh lengkap yang bisa langsung dijalankan ada di [11Dict.py](./11Dict.py).

## Membuat Dictionary

| Cara | Contoh | Hasil |
| --- | --- | --- |
| Kurung kurawal | `{"a": 1, "b": 2}` | dict dua item |
| Kosong | `{}` atau `dict()` | dict kosong |
| `dict(key=value)` | `dict(nama="Budi")` | `{'nama': 'Budi'}` |
| Dari list pasangan | `dict([("a", 1)])` | `{'a': 1}` |
| Comprehension | `{n: n * 2 for n in range(3)}` | `{0: 0, 1: 2, 2: 4}` |

```python
mahasiswa = {
    "nama": "Andi",
    "umur": 20,
    "jurusan": "Informatika",
}
kosong = {}
dari_pasangan = dict(nama="Budi", umur=21)

print(mahasiswa)
print(len(mahasiswa))       # 3
```

**Penting:** key harus unik. Jika ada key yang sama, nilai terakhir yang dipakai.

```python
print({"a": 1, "a": 2})     # {'a': 2}
```

## Akses Item

Ada dua cara: `[]` dan `get()`.

| Cara | Jika key tidak ada |
| --- | --- |
| `dict[key]` | `KeyError` |
| `dict.get(key)` | `None` |
| `dict.get(key, default)` | nilai `default` |

```python
print(mahasiswa["nama"])            # Andi

print(mahasiswa.get("alamat"))      # None
print(mahasiswa.get("alamat", "-")) # -

mahasiswa["alamat"]
# KeyError: 'alamat'
```

Pakai `get()` jika key mungkin tidak ada. Pakai `[]` jika key pasti ada, supaya kesalahan cepat terlihat.

## Menambah dan Mengubah Item

Caranya sama: assign ke key.

```python
nilai = {"matematika": 80}

nilai["fisika"] = 90        # key baru -> tambah
nilai["matematika"] = 85    # key lama -> ubah

print(nilai)                # {'matematika': 85, 'fisika': 90}
```

`setdefault(key, default)` menambah key **hanya jika** belum ada.

```python
nilai.setdefault("kimia", 70)   # ditambahkan
nilai.setdefault("fisika", 0)   # diabaikan, key sudah ada
```

## Menghapus Item

| Cara | Kegunaan | Jika key tidak ada |
| --- | --- | --- |
| `del d[key]` | Hapus item | `KeyError` |
| `d.pop(key)` | Hapus dan kembalikan value | `KeyError` |
| `d.pop(key, default)` | Sama, dengan nilai cadangan | kembalikan `default` |
| `d.popitem()` | Ambil pasangan terakhir | `KeyError` jika kosong |
| `d.clear()` | Kosongkan dict | — |

```python
data = {"a": 1, "b": 2, "c": 3, "d": 4}

del data["a"]
hilang = data.pop("b")          # 2
data.pop("z", "tidak ada")      # "tidak ada"
key, value = data.popitem()     # ('d', 4)
data.clear()                    # {}
```

## keys(), values(), items()

| Metode | Hasil |
| --- | --- |
| `keys()` | semua key |
| `values()` | semua value |
| `items()` | pasangan `(key, value)` |

```python
buah = {"apel": 5000, "jeruk": 7000, "mangga": 10000}

print(list(buah.keys()))    # ['apel', 'jeruk', 'mangga']
print(list(buah.values()))  # [5000, 7000, 10000]
print(list(buah.items()))   # [('apel', 5000), ('jeruk', 7000), ('mangga', 10000)]
print(sum(buah.values()))   # 22000
```

Ketiganya mengembalikan *view*, bukan list. View ikut berubah jika dict berubah. Bungkus dengan `list()` jika perlu list biasa.

## Looping

```python
for nama in buah:                       # loop key
    print(nama)

for nama, harga in buah.items():        # loop key + value
    print(nama, harga)

for nomor, (nama, harga) in enumerate(buah.items(), start=1):
    print(nomor, nama, harga)
```

## Cek Key

```python
print("apel" in buah)           # True
print("durian" in buah)         # False
print("durian" not in buah)     # True
print(5000 in buah.values())    # True, cek value harus lewat values()
```

`in` pada dict memeriksa **key**, bukan value.

## Dictionary Bersarang

Value boleh berupa dict lain. Aksesnya bertingkat.

```python
sekolah = {
    "kelas_10": {"jumlah": 30, "wali": "Bu Ani"},
    "kelas_11": {"jumlah": 28, "wali": "Pak Budi"},
}

print(sekolah["kelas_11"]["wali"])       # Pak Budi
sekolah["kelas_12"] = {"jumlah": 25, "wali": "Bu Citra"}
```

Gunakan `get()` berantai atau `try/except` jika levelnya mungkin tidak lengkap.

## Dict Comprehension

```python
kuadrat = {n: n ** 2 for n in range(1, 6)}
# {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

genap = {n: "genap" for n in range(6) if n % 2 == 0}
# {0: 'genap', 2: 'genap', 4: 'genap'}
```

Trik umum: tukar key dan value (hanya aman jika value unik).

```python
harga = {"apel": 5000, "jeruk": 7000}
kebalik = {v: k for k, v in harga.items()}
# {5000: 'apel', 7000: 'jeruk'}
```

## Menyalin Dictionary

```python
asli = {"a": 1, "b": 2}
salinan = asli.copy()

salinan["c"] = 3
print(asli)                 # {'a': 1, 'b': 2}
print(asli is salinan)      # False
```

`copy()` adalah *shallow copy*. Jika value berupa list atau dict, objek di dalamnya masih dipakai bersama. Untuk salinan penuh, pakai `copy.deepcopy()`.

## Menggabungkan Dictionary

| Cara | Catatan |
| --- | --- |
| `{**d1, **d2}` | key `d2` menimpa `d1` |
| `d1 \| d2` | Python 3.9+, hasil dict baru |
| `d1 \|= d2` | ubah `d1` di tempat |
| `d1.update(d2)` | ubah `d1` di tempat |

```python
d1 = {"a": 1, "b": 2}
d2 = {"b": 20, "c": 3}

print({**d1, **d2})     # {'a': 1, 'b': 20, 'c': 3}
print(d1 | d2)          # {'a': 1, 'b': 20, 'c': 3}
```

## fromkeys()

Membuat dict baru dari daftar key dengan satu value yang sama.

```python
stok = dict.fromkeys(["apel", "jeruk", "mangga"], 0)
# {'apel': 0, 'jeruk': 0, 'mangga': 0}
```

Jangan pakai value berupa list atau dict, karena semua key akan menunjuk ke objek yang **sama**.

```python
salah = dict.fromkeys(["a", "b"], [])
salah["a"].append(1)
print(salah)    # {'a': [1], 'b': [1]} -> ikut berubah
```

## Studi Kasus: Hitung Frekuensi Kata

```python
teks = "apel jeruk apel mangga jeruk apel"
hitung = {}

for kata in teks.split():
    hitung[kata] = hitung.get(kata, 0) + 1

print(hitung)       # {'apel': 3, 'jeruk': 2, 'mangga': 1}

urut = sorted(hitung.items(), key=lambda item: item[1], reverse=True)
print(urut)         # [('apel', 3), ('jeruk', 2), ('mangga', 1)]
```

## Kesalahan yang Sering Terjadi

* **`KeyError`** → key tidak ada. Pakai `get()` atau cek dengan `in` dulu.
* **`TypeError: unhashable type: 'list'`** → list dipakai sebagai key. Key harus angka, string, atau tuple.
* **Mengira `copy()` menyalin semua level** → itu *shallow copy*. Pakai `deepcopy()` untuk dict bersarang.
* **`dict.fromkeys(keys, [])`** → semua key memakai list yang sama. Pakai comprehension.
* **`in` dianggap mengecek value** → `in` mengecek key. Untuk value pakai `values()`.
* **Lupa key duplikat** → nilai terakhir menimpa nilai sebelumnya tanpa error.
* **Mengubah dict saat di-loop** → muncul `RuntimeError: dictionary changed size during iteration`. Loop salinannya: `for k in list(d.items())`.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
