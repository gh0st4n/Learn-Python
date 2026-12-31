"""
Sanic.py — contoh kode untuk catatan src/09Learn-a-Framework/Asynchronous/Modules/Sanic.md

Mencakup: handler async, routing, argumen URL dan query string,
Blueprint, middleware, dan cara menjalankan server.

Sanic tidak wajib terpasang untuk menjalankan file ini. Jika belum
ada, demo logika handler tetap jalan dan bagian Sanic menampilkan
panduan.

Pasang dulu jika ingin mencoba server:
    python3 -m pip install sanic

Jalankan demo:
    python3 "src/09Learn-a-Framework/Asynchronous/Modules/Sanic.py"

Jalankan server (setelah Sanic terpasang):
    python3 "src/09Learn-a-Framework/Asynchronous/Modules/Sanic.py" --run
"""

import asyncio
import sys


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 50)
    print(teks)
    print("=" * 50)


# =========================================================
# 0. Cek apakah Sanic tersedia
# =========================================================
try:
    from sanic import Sanic, response

    SANIC_ADA = True
except ImportError:
    SANIC_ADA = False

print("Sanic terpasang?", SANIC_ADA)
if not SANIC_ADA:
    print("Pasang dengan: python3 -m pip install sanic")


# =========================================================
# 1. Handler async: logika murni (tanpa Sanic)
# =========================================================
judul("1. Logika Handler Async")

async def pesan_halo(nama):
    """Handler async selalu memakai async def."""
    await asyncio.sleep(0)            # meniru operasi async kecil
    return {"pesan": f"Halo, {nama}!"}


async def hitung_tambah(a, b):
    await asyncio.sleep(0)
    return {"hasil": a + b}


async def demo_handler():
    hasil1 = await pesan_halo("Andi")
    hasil2 = await hitung_tambah(2, 3)
    return hasil1, hasil2


h1, h2 = asyncio.run(demo_handler())
print("handler halo    :", h1)
print("handler tambah  :", h2)


# =========================================================
# 2. Routing, parameter URL, query string
# =========================================================
judul("2. Routing dan Parameter")

print("Kalau Sanic terpasang, handler dihubungkan seperti ini:")
print('  @app.get("/")')
print('  @app.get("/halo/<nama>")           -> request.params / argumen')
print('  @app.get("/tambah")                 -> request.args.get("a")')
print()
print("Contoh logika URL dicek manual:")

def cocok(pola, path):
    """Versi sederhana pencocokan pola Sanic (<nama> = parameter)."""
    bagian_pola = pola.strip("/").split("/") if pola != "/" else []
    bagian_path = path.strip("/").split("/") if path != "/" else []
    if len(bagian_pola) != len(bagian_path):
        return None
    params = {}
    for p, v in zip(bagian_pola, bagian_path):
        if p.startswith("<") and p.endswith(">"):
            params[p[1:-1]] = v
        elif p != v:
            return None
    return params


for path in ["/", "/halo/Andi", "/tambah"]:
    print(f"  {path:14s} -> /halo/<nama>: {cocok('/halo/<nama>', path)}")


if SANIC_ADA:
    app = Sanic("belajar_sanic")

    @app.get("/")
    async def beranda(request):
        return response.text("Halo dari Sanic!")

    @app.get("/halo/<nama>")
    async def halo(request, nama):
        return response.json({"pesan": f"Halo, {nama}!"})

    @app.get("/tambah")
    async def tambah(request):
        a = int(request.args.get("a", 0))
        b = int(request.args.get("b", 0))
        return response.json({"hasil": a + b})

    @app.get("/belum")
    async def belum(request):
        return response.json({"pesan": "belum selesai"}, status=404)

    print("aplikasi dibuat :", app.name)
    print("Jumlah route    :", len(app.router.routes))
else:
    print("Sanic belum terpasang, server dilewati.")
    print("Struktur handler Sanic:")
    print('  @app.get("/halo/<nama>")')
    print("  async def halo(request, nama):")
    print('      return response.json({"pesan": f"Halo, {nama}!"})')


# =========================================================
# 3. Blueprint dan middleware (struktur)
# =========================================================
judul("3. Blueprint dan Middleware")

print("Blueprint: mengelompokkan route dalam file terpisah.")
print("  dari file api_buku.py:")
print("    bp = Blueprint('buku', url_prefix='/buku')")
print("    @bp.get('/')")
print("    async def daftar(request): ...")
print("  di app.py:")
print("    from api_buku import bp")
print("    app.blueprint(bp)          -> /buku/")
print()
print("Middleware: kode yang jalan sebelum/sesudah handler.")
print('  @app.middleware("request")')
print("  async def cek_token(request): ...")
print('  @app.middleware("response")')
print("  async def tambah_header(request, response): ...")

if SANIC_ADA:
    @app.middleware("request")
    async def catat(request):
        print(f"  [middleware] {request.method} {request.path}")

    from sanic.blueprints import Blueprint

    bp = Blueprint("buku", url_prefix="/buku")

    @bp.get("/")
    async def daftar_buku(request):
        return response.json({"buku": ["Belajar Python", "Struktur Data"]})

    app.blueprint(bp)
    print("Blueprint terpasang:", bp.name)


# =========================================================
# 4. Menjalankan server
# =========================================================
judul("4. Menjalankan Server")

if SANIC_ADA and "--run" in sys.argv:
    print("Server Sanic di http://127.0.0.1:8000")
    print("Coba: / , /halo/Andi , /tambah?a=2&b=3 , /buku/")
    app.run(host="127.0.0.1", port=8000, debug=True)
elif SANIC_ADA:
    print("Server tidak dijalankan otomatis.")
    print("Jalankan: python3 Sanic.py --run")
else:
    print("Demo selesai tanpa server karena Sanic belum terpasang.")
    print("Setelah terpasang:")
    print("  python3 Sanic.py          # demo, tanpa server")
    print("  python3 Sanic.py --run    # server di port 8000")


# =========================================================
# 5. Perbandingan singkat
# =========================================================
judul("5. Perbandingan Singkat")

print("Sanic    : async/await, cepat (uvloop), mirip Flask, punya Blueprint")
print("aiohttp  : async/await, client + server, lebih rendah level")
print("FastAPI  : async/await, validasi otomatis dari type hint, OpenAPI")
print("Flask    : sinkron, sederhana, ekosistem besar")
print()
print("Sanic cocok untuk: API cepat, WebSocket, server real-time")
