# FastAPI

**FastAPI** adalah framework web Python modern untuk membuat API. FastAPI memakai **type hint** Python untuk validasi data, serialisasi, dan dokumentasi otomatis. Semua handler bisa ditulis `async`.

FastAPI sering dipakai untuk backend API, microservice, dan melayani model machine learning.

Contoh lengkap yang bisa langsung dijalankan ada di [FastAPI.py](./FastAPI.py). Materi lain ada di [../00INDEX.md](../00INDEX.md).

## Memasang FastAPI

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install "fastapi[standard]"
```

| Package | Kegunaan |
| --- | --- |
| `fastapi` | Framework |
| `uvicorn` | Server ASGI untuk menjalankan FastAPI |
| `pydantic` | Validasi data berbasis type hint (ikut terpasang) |
| `starlette` | Dasar FastAPI (ikut terpasang) |

## Aplikasi Paling Kecil

```python
# app.py
from fastapi import FastAPI

app = FastAPI(title="Belajar FastAPI")


@app.get("/")
async def beranda():
    return {"pesan": "Halo dari FastAPI!"}
```

Jalankan:

```bash
uvicorn app:app --reload
# atau: python3 app.py jika ada blok uvicorn.run
```

Buka <http://127.0.0.1:8000> dan dokumentasi di <http://127.0.0.1:8000/docs>.

## Konsep Utama

| Konsep | Arti |
| --- | --- |
| `FastAPI()` | Objek aplikasi |
| `@app.get/post/put/delete` | Deklarasi route |
| `async def` atau `def` | Handler (async didukung penuh) |
| Type hint parameter | Validasi otomatis |
| `BaseModel` | Model data dari Pydantic (body JSON) |
| `HTTPException` | Mengembalikan error dengan status code |
| `/docs`, `/redoc` | Dokumentasi API otomatis |

## Path, Query, dan Body

Aturan penting FastAPI:

| Bentuk parameter | Contoh | Arti |
| --- | --- | --- |
| Ada di path | `async def halo(nama: str)` dengan `/halo/{nama}` | Path parameter |
| Ada nilai default | `async def daftar(kelas: str \| None = None)` | Query parameter |
| Bertipe `BaseModel` | `async def tambah(siswa: Siswa)` | Body JSON |
| Bukan tipe simpel | `dict`, `list`, model | Body JSON |

```python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()


class Siswa(BaseModel):
    nama: str = Field(min_length=1)
    nilai: int = Field(ge=0, le=100)
    kelas: str = "-"


@app.get("/halo/{nama}")
async def halo(nama: str):
    return {"pesan": f"Halo, {nama}!"}


@app.get("/siswa/")
async def daftar(kelas: str | None = None):
    return {"filter": kelas}
```

## Validasi Data dengan Pydantic

**Pydantic** memeriksa data masuk berdasarkan type hint. Data yang salah otomatis mendapat respons `422 Unprocessable Entity` berisi penjelasan.

```python
class Siswa(BaseModel):
    nama: str = Field(min_length=1)
    nilai: int = Field(ge=0, le=100)
    kelas: str = "-"


@app.post("/siswa/", status_code=201)
async def tambah(siswa: Siswa):
    return siswa
```

| Aturan `Field` | Arti |
| --- | --- |
| `min_length=1` | Panjang minimal 1 |
| `max_length=100` | Panjang maksimal 100 |
| `ge=0` | Lebih besar atau sama dengan 0 |
| `le=100` | Lebih kecil atau sama dengan 100 |
| `default="-..."` | Nilai default (opsional) |

Contoh body JSON:

```json
{"nama": "Andi", "nilai": 82, "kelas": "XI-A"}
```

Jika `nilai` diisi `150`, FastAPI membalas `422` dengan daftar error secara otomatis.

## HTTPException: Error yang Rapi

```python
@app.get("/siswa/{index}")
async def detail(index: int):
    if index < 0 or index >= len(siswa_db):
        raise HTTPException(status_code=404, detail="siswa tidak ditemukan")
    return siswa_db[index]
```

`index: int` otomatis dikonversi ke `int`. Kalau URL berisi `/siswa/abc`, FastAPI membalas `422`.

| Status | Arti | Kapan |
| --- | --- | --- |
| `200` | OK | Sukses |
| `201` | Created | Setelah POST membuat data |
| `204` | No Content | Sukses tanpa body (DELETE) |
| `400` | Bad Request | Input salah secara logika |
| `404` | Not Found | Data tidak ada |
| `422` | Unprocessable Entity | Validasi otomatis Pydantic gagal |

## Dokumentasi Otomatis

| Alamat | Isi |
| --- | --- |
| `/docs` | Swagger UI, bisa coba request langsung |
| `/redoc` | ReDoc, tampilan dokumentasi lain |
| `/openapi.json` | Skema OpenAPI (JSON) |

Dokumentasi dibuat dari route, parameter, type hint, dan model Pydantic. Tidak perlu menulis dokumentasi manual.

## Menjalankan Server

```bash
uvicorn app:app --reload --host 127.0.0.1 --port 8000
```

| Atribut | Arti |
| --- | --- |
| `app:app` | File `app.py`, objek `app` |
| `--reload` | Muat ulang saat kode berubah (pengembangan) |
| `--host` / `--port` | Alamat dan port |
| `--workers 4` | Jumlah proses worker (produksi) |

## Struktur Proyek

```text
proyek/
├── app/
│   ├── __init__.py
│   ├── main.py         # FastAPI(), include_router
│   ├── models.py       # BaseModel
│   ├── routers/
│   │   └── siswa.py    # APIRouter
│   └── database.py
├── tests/
└── requirements.txt
```

`APIRouter` mirip Blueprint di Flask/Sanic: mengelompokkan route.

```python
from fastapi import APIRouter

router = APIRouter(prefix="/siswa", tags=["siswa"])


@router.get("/")
async def daftar():
    return {"siswa": []}
```

```python
# main.py
from fastapi import FastAPI
from .routers import siswa

app = FastAPI()
app.include_router(siswa.router)
```

## FastAPI vs. Flask vs. Django

| Aspek | FastAPI | Flask | Django |
| --- | --- | --- | --- |
| Gaya | Modern, async | Minimalis | Lengkap |
| Validasi | Otomatis (Pydantic) | Manual | Form/Model |
| Dokumentasi API | Otomatis | Perlu library | Perlu library |
| ORM bawaan | Tidak | Tidak | Ya |
| Panel admin | Tidak | Tidak | Ya |
| Cocok untuk | API JSON | Web kecil | Situs lengkap |

## Kapan Pakai FastAPI?

| Kebutuhan | Pilihan |
| --- | --- |
| API JSON untuk frontend/mobile | FastAPI |
| Microservice | FastAPI |
| Backend model machine learning | FastAPI |
| Situs dengan admin dan halaman HTML | Django |
| Belajar web paling sederhana | Flask |

## Kesalahan yang Sering Terjadi

* **Memakai `def` untuk handler yang memanggil kode blocking** → FastAPI menjalankannya di thread terpisah, tetapi lebih baik pakai `async def` + library async.
* **Memakai `time.sleep()` di `async def`** → memblokir semua request. Pakai `await asyncio.sleep()`.
* **Lupa `status_code=201` pada POST** → respons tetap `200`, padahal data baru dibuat.
* **Mengembalikan `raise HTTPException(...)` dengan `return`** → harus `raise`, bukan `return`.
* **Mengira semua parameter jadi query** → parameter yang ada di path dan tanpa default jadi path parameter.
* **Lupa mengimpor `BaseModel` dari `pydantic`** → error import.
* **Menjalankan `uvicorn` tanpa `--reload` saat belajar** → perubahan kode tidak terbaca sampai restart.
* **Memakai `--reload` di produksi** → tidak aman dan boros. Pakai `--workers`.
* **Mengembalikan objek yang tidak bisa diserialisasi** → FastAPI membalas error. Kembalikan dict, list, atau model Pydantic.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
