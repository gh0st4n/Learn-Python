# Pydantic

**Pydantic** adalah library Python untuk **validasi data saat runtime** memakai anotasi tipe. Class yang mewarisi `BaseModel` akan memeriksa tipe data yang masuk, mengubah tipe jika cocok, dan melempar `ValidationError` jika data salah.

Berbeda dengan `mypy` yang memeriksa sebelum program jalan, Pydantic memeriksa data **ketika program berjalan**. Cocok untuk data dari luar seperti request API, file JSON, form, atau variabel lingkungan.

Contoh kode pendamping ada di [Pydantic.py](./Pydantic.py). Daftar isi Static Typing ada di [00INDEX.md](../00INDEX.md).

## Kenapa Pydantic?

| Tanpa Pydantic | Dengan Pydantic |
| --- | --- |
| `dict` dari JSON tanpa jaminan isi | Data divalidasi ke class |
| Cek manual `if "nama" not in data` | Cukup anotasi tipe |
| `"25"` tetap string | `"25"` diubah jadi `25` |
| Error tersebar | `ValidationError` terstruktur |

## Instalasi

```bash
pip install pydantic

# cek versi
python3 -c "import pydantic; print(pydantic.__version__)"
```

> Materi ini memakai **Pydantic v2** (API `model_dump`, `model_validate`, `field_validator`). Di v1 nama method-nya berbeda (`dict()`, `parse_obj()`, `validator`).

## BaseModel Dasar

```python
from pydantic import BaseModel


class User(BaseModel):
    nama: str
    umur: int
    aktif: bool = True


u = User(nama="Andi", umur="25")
print(u)            # nama='Andi' umur=25 aktif=True
print(u.umur)       # 25 (int, bukan str)
```

Pydantic mengubah `"25"` menjadi `25` jika nilainya bisa dikonversi. Jika tidak bisa, muncul `ValidationError`.

```python
from pydantic import BaseModel


class User(BaseModel):
    nama: str
    umur: int


u = User(nama="Andi", umur=25)
print(u.nama, u.umur)     # Andi 25
```

## Default dan Opsional

```python
from pydantic import BaseModel


class Item(BaseModel):
    nama: str
    jumlah: int = 1
    catatan: str | None = None


i = Item(nama="Buku")
print(i)            # nama='Buku' jumlah=1 catatan=None
```

| Bentuk | Arti |
| --- | --- |
| `nama: str` | Wajib diisi |
| `jumlah: int = 1` | Tidak wajib, default `1` |
| `catatan: str \| None = None` | Boleh `None`, default `None` |
| `harga: float` | Wajib, angka desimal |

## Field: Batasan Nilai

`Field` menambah aturan seperti panjang minimum, batas angka, dan deskripsi.

```python
from pydantic import BaseModel, Field


class Produk(BaseModel):
    nama: str = Field(min_length=2, max_length=50)
    harga: float = Field(gt=0, description="Harga dalam rupiah")
    stok: int = Field(ge=0, default=0)


p = Produk(nama="Pensil", harga=3000)
print(p)            # nama='Pensil' harga=3000.0 stok=0
```

| Parameter `Field` | Arti |
| --- | --- |
| `min_length`, `max_length` | Panjang string/list |
| `gt`, `ge` | Lebih dari, lebih dari atau sama dengan |
| `lt`, `le` | Kurang dari, kurang dari atau sama dengan |
| `default` | Nilai bawaan |
| `description` | Keterangan (muncul di skema JSON) |

## Model Bersarang

Model bisa berisi model lain. `dict` yang masuk otomatis diubah menjadi objek.

```python
from pydantic import BaseModel


class Alamat(BaseModel):
    kota: str
    kode_pos: str


class Pelanggan(BaseModel):
    nama: str
    alamat: Alamat


c = Pelanggan(nama="Andi", alamat={"kota": "Bandung", "kode_pos": "40111"})
print(c.alamat.kota)        # Bandung
```

```python
from pydantic import BaseModel


class Alamat(BaseModel):
    kota: str
    kode_pos: str


class Pelanggan(BaseModel):
    nama: str
    alamat: Alamat


c = Pelanggan(nama="Andi", alamat=Alamat(kota="Bandung", kode_pos="40111"))
print(c)
```

Daftar model juga didukung: `pesanan: list[Item]`.

## Validator Khusus

Gunakan `@field_validator` untuk aturan satu field, dan `@model_validator` untuk aturan yang melihat beberapa field sekaligus.

```python
from pydantic import BaseModel, field_validator, model_validator


class Akun(BaseModel):
    email: str
    kata_sandi: str

    @field_validator("email")
    @classmethod
    def email_harus_at(cls, v):
        if "@" not in v:
            raise ValueError("email harus mengandung @")
        return v.lower()

    @model_validator(mode="after")
    def sandi_minimal(self):
        if len(self.kata_sandi) < 6:
            raise ValueError("kata sandi minimal 6 karakter")
        return self


a = Akun(email="Andi@Contoh.com", kata_sandi="rahasia123")
print(a)            # email='andi@contoh.com'
```

| Dekorator | Kapan dipakai |
| --- | --- |
| `@field_validator("nama")` | Memeriksa atau mengubah satu field |
| `@model_validator(mode="after")` | Memeriksa objek setelah semua field diisi |

## ValidationError

Jika data salah, Pydantic melempar `ValidationError`. Error bisa diambil satu per satu.

```python
from pydantic import BaseModel, ValidationError


class User(BaseModel):
    nama: str
    umur: int


try:
    User(nama="Andi", umur="bukan angka")
except ValidationError as e:
    print(e.error_count())        # 2
    for err in e.errors():
        print(err["loc"], "->", err["msg"])
```

Keluaran kira-kira:

```text
2
('umur',) -> Input should be a valid integer, unable to parse string as an integer
('nama',) -> Field required
```

Pesan persisnya bisa sedikit berbeda tergantung versi Pydantic.

## model_dump dan JSON

```python
from pydantic import BaseModel


class User(BaseModel):
    nama: str
    umur: int
    aktif: bool = True


u = User(nama="Andi", umur=25)
print(u.model_dump())          # {'nama': 'Andi', 'umur': 25, 'aktif': True}
print(u.model_dump_json())     # {"nama":"Andi","umur":25,"aktif":true}
print(u.model_dump(exclude={"aktif"}))
```

| Method | Fungsi |
| --- | --- |
| `model_dump()` | Ubah jadi `dict` |
| `model_dump_json()` | Ubah jadi string JSON |
| `model_validate(data)` | Buat model dari `dict` |
| `model_validate_json(teks)` | Buat model dari string JSON |
| `model_fields` | Daftar field |

```python
from pydantic import BaseModel


class User(BaseModel):
    nama: str
    umur: int


u1 = User.model_validate({"nama": "Budi", "umur": 30})
u2 = User.model_validate_json('{"nama": "Citra", "umur": 22}')
print(u1)
print(u2)
```

## Konfigurasi Model

Aturan model bisa diatur lewat `model_config`.

```python
from pydantic import BaseModel, ConfigDict


class User(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    nama: str
    umur: int


u = User(nama="  Andi  ", umur=25)
print(u.nama)          # 'Andi'
```

| Opsi | Arti |
| --- | --- |
| `extra="forbid"` | Tolak field yang tidak dikenal |
| `extra="ignore"` | Abaikan field yang tidak dikenal (default) |
| `str_strip_whitespace=True` | Hapus spasi di awal/akhir string |
| `strict=True` | Jangan konversi tipe otomatis |

## Pydantic vs. dataclass

| Aspek | `dataclass` | `BaseModel` Pydantic |
| --- | --- | --- |
| Validasi tipe saat runtime | Tidak | Ya |
| Konversi tipe otomatis | Tidak | Ya |
| Error terstruktur | Tidak | `ValidationError` |
| Kecepatan | Lebih cepat | Sedikit lebih lambat |
| Cocok untuk | Data internal | Data dari luar |

## Pydantic di FastAPI

FastAPI memakai Pydantic untuk validasi request dan serialisasi response.

```python
from fastapi import FastAPI
from pydantic import BaseModel


class Item(BaseModel):
    nama: str
    harga: float


app = FastAPI()


@app.post("/items")
def buat_item(item: Item):
    return {"item": item, "total": item.harga * 1.11}
```

Jika `pydantic` belum terpasang: `pip install pydantic`. FastAPI sudah memasangnya otomatis.

## Kapan Pakai Pydantic?

| Kebutuhan | Pilihan |
| --- | --- |
| Validasi request API | Pydantic (otomatis di FastAPI) |
| Baca konfigurasi dari env/JSON | Pydantic (`pydantic-settings`) |
| Data internal yang sudah pasti | `dataclass` |
| Hanya ingin cek tipe saat coding | `mypy`/`pyright` |

## Kesalahan yang Sering Terjadi

* **Mengira Pydantic memeriksa semua kode** → Pydantic hanya memvalidasi class `BaseModel` yang dipakai.
* **Lupa memasang package** → `ModuleNotFoundError: No module named 'pydantic'`. Jalankan `pip install pydantic`.
* **Memakai API Pydantic v1 di v2** → `parse_obj`, `.dict()`, dan `validator` sudah diganti `model_validate`, `model_dump`, dan `field_validator`.
* **Mengira `"25"` tetap string** → Pydantic v2 mengonversi jika cocok. Pakai `strict=True` jika tidak ingin konversi.
* **Tidak menangkap `ValidationError`** → data salah membuat program berhenti. Tangkap dengan `try/except ValidationError`.
* **Mengandalkan pesan error yang sama persis** → teks pesan bisa berubah antar versi. Periksa `loc` dan `type`.
* **`@field_validator` tanpa `@classmethod`** → error saat class dibuat.
* **Field dengan tipe `str` menerima angka** → Pydantic mengubah `25` jadi `"25"`. Jika tidak mau, pakai `strict=True`.
* **Lupa `return v` di validator** → nilai field menjadi `None`.
* **Mengira `model_dump()` mengembalikan objek yang sama** → hasilnya `dict` baru, bukan referensi.
* **Memakai `extra="forbid"` tanpa sengaja** → field tambahan dari klien ditolak. Pilih `ignore` atau `allow` sesuai kebutuhan.

## Ringkasan

| Konsep | Intinya |
| --- | --- |
| `BaseModel` | Class data tervalidasi |
| `Field` | Batasan nilai |
| Model bersarang | Validasi struktur bertingkat |
| `@field_validator` | Validasi satu field |
| `@model_validator` | Validasi beberapa field |
| `ValidationError` | Error terstruktur |
| `model_dump` / `model_validate` | Konversi dict/JSON |

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
