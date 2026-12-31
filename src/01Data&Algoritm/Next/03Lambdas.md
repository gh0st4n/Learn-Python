# Lambdas

**Lambda** adalah fungsi tanpa nama yang ditulis dalam satu baris. Lambda dipakai untuk fungsi kecil yang dipakai sekali, biasanya sebagai argumen fungsi lain.

Contoh lengkap yang bisa langsung dijalankan ada di [03Lambdas.py](./03Lambdas.py).

## Bentuk Dasar

```python
# format: lambda parameter: ekspresi
kuadrat = lambda x: x * x
tambah = lambda a, b: a + b
sapa = lambda nama: f"Halo, {nama}!"

print(kuadrat(5))      # 25
print(tambah(2, 3))    # 5
print(sapa("Andi"))    # Halo, Andi!
```

Lambda bisa langsung dipanggil tanpa disimpan di nama:

```python
print((lambda x: x * x)(7))    # 49
```

## Lambda vs def

```python
# lambda
kuadrat = lambda x: x * x

# def
def kuadrat_def(x):
    return x * x
```

Keduanya menghasilkan fungsi yang sama. Bedanya:

| Aspek | Lambda | `def` |
| --- | --- | --- |
| Nama | Opsional (biasanya anonim) | Wajib punya nama |
| Isi | Satu ekspresi | Banyak baris |
| `return` | Otomatis dari ekspresi terakhir | Harus ditulis |
| Docstring | Tidak bisa | Bisa |
| Cocok untuk | Fungsi kecil sekali pakai | Fungsi yang dipakai berulang |

Lambda tidak bisa berisi `if` statement, `for`, `while`, atau `try`. Ia hanya bisa berisi satu **ekspresi**. Percabangan `if ... else ...` dalam bentuk ekspresi boleh:

```python
nilai = lambda n: "lulus" if n >= 75 else "tidak lulus"
print(nilai(80))    # lulus
print(nilai(60))    # tidak lulus
```

## Paling Sering Dipakai: `key`

Lambda paling berguna sebagai `key` di `sorted`, `min`, `max`.

```python
siswa = [
    {"nama": "Andi", "nilai": 80},
    {"nama": "Budi", "nilai": 95},
    {"nama": "Citra", "nilai": 70},
]

print(sorted(siswa, key=lambda s: s["nilai"]))
print(max(siswa, key=lambda s: s["nilai"])["nama"])    # Budi
```

Urut berdasarkan dua hal sekaligus: nilai turun, lalu nama naik.

```python
urut = sorted(siswa, key=lambda s: (-s["nilai"], s["nama"]))
```

Fungsi bawaan yang cocok dipakai langsung sebagai `key`:

```python
kata = ["python", "go", "rust", "c"]

print(sorted(kata, key=len))                  # urut panjang
print(sorted(kata, key=lambda k: (len(k), k)))  # panjang, lalu abjad
```

## map, filter, reduce

| Fungsi | Tugas | Bentuk lain |
| --- | --- | --- |
| `map` | Ubah setiap item | list comprehension |
| `filter` | Ambil item yang lolos syarat | list comprehension |
| `reduce` | Gabung jadi satu nilai | loop |

```python
from functools import reduce

angka = [1, 2, 3, 4, 5, 6]

print(list(map(lambda x: x * x, angka)))        # [1, 4, 9, 16, 25, 36]
print(list(filter(lambda x: x % 2 == 0, angka))) # [2, 4, 6]
print(reduce(lambda a, b: a + b, angka))         # 21
```

Versi comprehension biasanya lebih jelas:

```python
print([x * x for x in angka])            # sama dengan map
print([x for x in angka if x % 2 == 0])  # sama dengan filter
```

## Lambda di Dalam Fungsi

Fungsi bisa menerima fungsi lain sebagai parameter (disebut *higher-order function*).

```python
def urutkan(data, kunci):
    return sorted(data, key=kunci)


data = [(1, "b"), (3, "a"), (2, "c")]
print(urutkan(data, lambda x: x[0]))    # urut angka
print(urutkan(data, lambda x: x[1]))    # urut huruf
```

## Lambda sebagai Closure

**Closure** adalah fungsi yang mengingat variabel dari tempat ia dibuat.

```python
pengali = lambda faktor: lambda x: x * faktor

kali_dua = pengali(2)
kali_sepuluh = pengali(10)

print(kali_dua(5))         # 10
print(kali_sepuluh(5))     # 50
```

`kali_dua` mengingat `faktor = 2`, `kali_sepuluh` mengingat `faktor = 10`.

## Jebakan: Late Binding

Lambda di dalam loop mengingat **variabel**, bukan nilainya saat itu.

```python
salah = [lambda: i for i in range(3)]
print([f() for f in salah])      # [2, 2, 2], bukan [0, 1, 2]
```

Semua lambda membaca `i` yang sama, dan `i` bernilai `2` saat loop selesai. Perbaiki dengan argumen default yang mengikat nilai sekarang:

```python
benar = [lambda i=i: i for i in range(3)]
print([f() for f in benar])      # [0, 1, 2]
```

## Lambda di Dict: Tabel Operasi

Lambda cocok untuk tabel fungsi kecil:

```python
operasi = {
    "tambah": lambda a, b: a + b,
    "kurang": lambda a, b: a - b,
    "kali": lambda a, b: a * b,
}

print(operasi["kali"](6, 7))     # 42
```

## Kapan Jangan Pakai Lambda

| Kondisi | Lebih baik pakai |
| --- | --- |
| Logika lebih dari satu ekspresi | `def` |
| Rumus sulit dibaca dalam satu baris | `def` |
| Fungsi dipakai di beberapa tempat | `def` |
| Butuh docstring atau nama jelas di traceback | `def` |
| Perlu mengubah data di dalam (assignment) | `def` |

Nama pada lambda di traceback hanya `<lambda>`, jadi sulit dilacak. Jika fungsi punya nama yang jelas, tulis dengan `def`.

## Kesalahan yang Sering Terjadi

* **Menaruh statement di lambda** → `SyntaxError`. Lambda hanya menerima satu ekspresi.
* **Mengira lambda selalu lebih cepat** → kecepatannya kurang lebih sama dengan `def`. Lambda bukan alat optimasi.
* **Lambda di loop tanpa `i=i`** → semua lambda memakai nilai terakhir (late binding).
* **Memakai lambda untuk logika panjang** → kode jadi sulit dibaca. Pakai `def`.
* **Mengira `map`/`filter` mengembalikan list** → di Python 3 hasilnya *iterator*. Bungkus dengan `list()` jika perlu list.
* **Lupa `reduce` harus diimport** → `from functools import reduce`. `reduce` bukan lagi fungsi bawaan di Python 3.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
