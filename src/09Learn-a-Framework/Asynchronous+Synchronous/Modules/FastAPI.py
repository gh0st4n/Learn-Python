"""
FastAPI.py — contoh kode untuk catatan src/09Learn-a-Framework/Asynchronous+Synchronous/Modules/FastAPI.md

Mencakup: validasi data ala Pydantic, handler async, routing
(path/query/body), HTTPException, dokumentasi otomatis, dan cara
menjalankan server.

FastAPI tidak wajib terpasang untuk menjalankan file ini. Jika belum
ada, demo logika validasi dan handler tetap jalan dan bagian FastAPI
menampilkan panduan.

Pasang dulu jika ingin mencoba server:
    python3 -m pip install "fastapi[standard]"

Jalankan demo:
    python3 "src/09Learn-a-Framework/Asynchronous+Synchronous/Modules/FastAPI.py"

Jalankan server (setelah FastAPI terpasang):
    python3 "src/09Learn-a-Framework/Asynchronous+Synchronous/Modules/FastAPI.py" --run
"""

import asyncio
import sys


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 50)
    print(teks)
    print("=" * 50)


# =========================================================
# 0. Cek apakah FastAPI tersedia
# =========================================================
try:
    from fastapi import FastAPI, HTTPException
    from pydantic import BaseModel, Field

    FASTAPI_ADA = True
except ImportError:
    FASTAPI_ADA = False

print("FastAPI terpasang?", FASTAPI_ADA)
if not FASTAPI_ADA:
    print('Pasang dengan: python3 -m pip install "fastapi[standard]"')


# =========================================================
# 1. Validasi data ala Pydantic (tanpa FastAPI)
# =========================================================
judul("1. Validasi Data Ala Pydantic")

def validasi_siswa(data):
    """Tiruan model Pydantic: cek tipe dan batas nilai."""
    if not isinstance(data.get("nama"), str) or not data["nama"].strip():
        raise ValueError("nama wajib diisi dan harus teks")
    nilai = data.get("nilai")
    if not isinstance(nilai, int):
        raise ValueError("nilai harus int")
    if not 0 <= nilai <= 100:
        raise ValueError("nilai harus 0 sampai 100")
    return {"nama": data["nama"].strip(), "nilai": nilai, "kelas": data.get("kelas", "-")}


print("data valid      :", validasi_siswa({"nama": "Andi", "nilai": 82, "kelas": "XI-A"}))

for salah in [
    {"nama": "", "nilai": 80},
    {"nama": "Budi", "nilai": "80"},
    {"nama": "Citra", "nilai": 150},
]:
    try:
        validasi_siswa(salah)
    except ValueError as e:
        print("ditolak         :", e)


if FASTAPI_ADA:
    class Siswa(BaseModel):
        nama: str = Field(min_length=1)
        nilai: int = Field(ge=0, le=100)
        kelas: str = "-"

    print("model Pydantic  :", Siswa(nama="Andi", nilai=82))
else:
    print("Pydantic belum terpasang, model class dilewati.")
    print("Bentuk aslinya:")
    print("  class Siswa(BaseModel):")
    print("      nama: str = Field(min_length=1)")
    print("      nilai: int = Field(ge=0, le=100)")


# =========================================================
# 2. Handler async: logika murni
# =========================================================
judul("2. Handler Async")

siswa_db = [
    {"nama": "Andi", "kelas": "XI-A", "nilai": 82},
    {"nama": "Citra", "kelas": "XI-A", "nilai": 95},
]

async def daftar_siswa(kelas=None):
    """Query string opsional: ?kelas=XI-A."""
    await asyncio.sleep(0)
    data = [s for s in siswa_db if kelas is None or s["kelas"] == kelas]
    return {"jumlah": len(data), "siswa": data}


async def detail_siswa(index):
    """Path parameter: /siswa/0."""
    await asyncio.sleep(0)
    if index < 0 or index >= len(siswa_db):
        raise LookupError("siswa tidak ditemukan")
    return siswa_db[index]


async def demo():
    return (
        await daftar_siswa(),
        await daftar_siswa("XI-A"),
        await detail_siswa(1),
    )


semua, kelas_a, detail = asyncio.run(demo())
print("semua           :", semua)
print("kelas XI-A      :", kelas_a)
print("detail index 1  :", detail)


# =========================================================
# 3. Routing dan parameter di FastAPI
# =========================================================
judul("3. Routing dan Parameter")

print("Kalau FastAPI terpasang, handler dipasang seperti ini:")
print('  @app.get("/siswa/")')
print("  async def daftar(kelas: str | None = None): ...")
print("  -> parameter tanpa default = path param")
print("  -> parameter dengan default = query param")
print("  -> parameter bertipe model Pydantic = body JSON")
print()

if FASTAPI_ADA:
    app = FastAPI(title="Belajar FastAPI")

    @app.get("/")
    async def beranda():
        return {"pesan": "Halo dari FastAPI!"}

    @app.get("/halo/{nama}")
    async def halo(nama: str):
        return {"pesan": f"Halo, {nama}!"}

    @app.get("/siswa/")
    async def daftar(kelas: str | None = None):
        data = [s for s in siswa_db if kelas is None or s["kelas"] == kelas]
        return {"jumlah": len(data), "siswa": data}

    @app.get("/siswa/{index}")
    async def detail(index: int):
        if index < 0 or index >= len(siswa_db):
            raise HTTPException(status_code=404, detail="siswa tidak ditemukan")
        return siswa_db[index]

    @app.post("/siswa/", status_code=201)
    async def tambah(siswa: Siswa):
        data = siswa.model_dump()
        siswa_db.append(data)
        return data

    print("aplikasi dibuat :", app.title)
    print("daftar route    :", [r.path for r in app.routes if hasattr(r, "path")][:6])
else:
    print("FastAPI belum terpasang, server dilewati.")
    print("Struktur handler:")
    print('  @app.get("/halo/{nama}")')
    print("  async def halo(nama: str):")
    print('      return {"pesan": f"Halo, {nama}!"}')


# =========================================================
# 4. Dokumentasi otomatis
# =========================================================
judul("4. Dokumentasi Otomatis")

print("FastAPI membuat dokumentasi API otomatis dari type hint:")
print("  /docs   -> Swagger UI (bisa coba request di browser)")
print("  /redoc  -> ReDoc")
print("  /openapi.json -> skema OpenAPI")


# =========================================================
# 5. Menjalankan server
# =========================================================
judul("5. Menjalankan Server")

if FASTAPI_ADA and "--run" in sys.argv:
    import uvicorn

    print("Server FastAPI di http://127.0.0.1:8000")
    print("Buka juga: http://127.0.0.1:8000/docs")
    uvicorn.run(app, host="127.0.0.1", port=8000)
elif FASTAPI_ADA:
    print("Server tidak dijalankan otomatis.")
    print("Jalankan: python3 FastAPI.py --run")
else:
    print("Demo selesai tanpa server karena FastAPI belum terpasang.")
    print("Setelah terpasang:")
    print("  python3 FastAPI.py          # demo, tanpa server")
    print("  python3 FastAPI.py --run    # server di port 8000")
    print("  atau: uvicorn nama_modul:app --reload")


# =========================================================
# 6. Perbandingan singkat
# =========================================================
judul("6. Perbandingan Singkat")

print("FastAPI  : async, validasi otomatis dari type hint, OpenAPI otomatis")
print("Flask    : sinkron, sederhana, tambah validasi sendiri")
print("Django   : lengkap (ORM, admin, auth), sinkron sebagian besar")
print("Sanic    : async, mirip Flask, tanpa validasi otomatis")
print()
print("FastAPI cocok untuk: API JSON, microservice, backend model ML")
