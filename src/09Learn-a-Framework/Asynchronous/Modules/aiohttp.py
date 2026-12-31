"""
aiohttp.py — contoh kode untuk catatan src/09Learn-a-Framework/Asynchronous/Modules/aiohttp.md

Mencakup: dasar async/await, client HTTP (ClientSession),
permintaan paralel dengan asyncio.gather, server web aiohttp
(Application, route, handler), dan cara menjalankan.

aiohttp tidak wajib terpasang untuk menjalankan file ini. Jika belum
ada, demo asyncio tetap jalan dan bagian aiohttp menampilkan panduan.

Pasang dulu jika ingin mencoba client/server:
    python3 -m pip install aiohttp

Jalankan demo:
    python3 "src/09Learn-a-Framework/Asynchronous/Modules/aiohttp.py"

Jalankan server (setelah aiohttp terpasang):
    python3 "src/09Learn-a-Framework/Asynchronous/Modules/aiohttp.py" --run
"""

import asyncio
import sys
import time


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 50)
    print(teks)
    print("=" * 50)


# =========================================================
# 0. Cek apakah aiohttp tersedia
# =========================================================
try:
    import aiohttp
    from aiohttp import web

    AIOHTTP_ADA = True
except ImportError:
    AIOHTTP_ADA = False

print("aiohttp terpasang?", AIOHTTP_ADA)
if not AIOHTTP_ADA:
    print("Pasang dengan: python3 -m pip install aiohttp")


# =========================================================
# 1. Dasar async/await (asyncio, tanpa aiohttp)
# =========================================================
judul("1. Dasar async/await")

async def kirim_barang(nama, jeda):
    """Fungsi async. await menunggu tanpa menghentikan tugas lain."""
    print(f"  mulai kirim {nama}")
    await asyncio.sleep(jeda)        # menunggu (tidak memblokir tugas lain)
    print(f"  selesai kirim {nama}")
    return f"{nama} terkirim"


async def demo_asyncio():
    # Dua tugas berjalan bergantian selama menunggu
    hasil = await asyncio.gather(
        kirim_barang("paket-A", 0.02),
        kirim_barang("paket-B", 0.01),
    )
    return hasil


hasil = asyncio.run(demo_asyncio())
print("hasil gather    :", hasil)


# =========================================================
# 2. Client HTTP: ClientSession
# =========================================================
judul("2. Client HTTP: ClientSession")

async def ambil_teks(url):
    """Ambil isi URL. Hanya jalan jika aiohttp terpasang."""
    timeout = aiohttp.ClientTimeout(total=10)
    async with aiohttp.ClientSession(timeout=timeout) as session:
        async with session.get(url) as resp:
            return resp.status, await resp.text()


if AIOHTTP_ADA:
    status, isi = asyncio.run(ambil_teks("https://example.com"))
    print("status          :", status)
    print("panjang isi     :", len(isi))
else:
    print("aiohttp belum terpasang, client dilewati.")
    print("Kode aslinya:")
    print("  async with aiohttp.ClientSession() as session:")
    print("      async with session.get(url) as resp:")
    print("          status = resp.status")
    print("          teks = await resp.text()")


# =========================================================
# 3. Banyak request paralel dengan gather
# =========================================================
judul("3. Request Paralel")

async def ambil_semua(urls):
    tasks = [ambil_teks(url) for url in urls]
    return await asyncio.gather(*tasks)


if AIOHTTP_ADA:
    urls = ["https://example.com", "https://example.org"]
    status_list = asyncio.run(ambil_semua(urls))
    print("status          :", [s for s, _ in status_list])
else:
    # Demo paralel dengan coroutine tiruan (tidak butuh internet)
    async def ambil_palsu(nama, jeda):
        await asyncio.sleep(jeda)
        return f"{nama}: ok"

    async def demo_paralel():
        return await asyncio.gather(
            ambil_palsu("url-1", 0.02),
            ambil_palsu("url-2", 0.01),
            ambil_palsu("url-3", 0.015),
        )

    print("aiohttp belum terpasang, pakai tiruan:")
    print("  paralel         :", asyncio.run(demo_paralel()))
    print("  Cukup await asyncio.gather(*[ambil_teks(u) for u in urls])")


# =========================================================
# 4. Server web: Application, route, handler
# =========================================================
judul("4. Server Web aiohttp")

async def beranda(request):
    """Handler: terima request, kembali web.Response."""
    return web.Response(text="Halo dari aiohttp!")


async def halo(request):
    """Ambil parameter dari URL: /halo/{nama}."""
    nama = request.match_info["nama"]
    return web.json_response({"pesan": f"Halo, {nama}!"})


async def tambah(request):
    """Ambil query string: /tambah?a=2&b=3."""
    a = int(request.query.get("a", 0))
    b = int(request.query.get("b", 0))
    return web.json_response({"hasil": a + b})


def buat_app():
    """Susun aplikasi aiohttp."""
    app = web.Application()
    app.router.add_get("/", beranda)
    app.router.add_get("/halo/{nama}", halo)
    app.router.add_get("/tambah", tambah)
    return app


if AIOHTTP_ADA:
    app = buat_app()
    print("aplikasi dibuat :", type(app).__name__)
    print("route           :", [r.resource.canonical for r in app.router.routes()])
    print("Jalankan server : python3 aiohttp.py --run")
else:
    print("aiohttp belum terpasang, server dilewati.")
    print("Struktur server:")
    print("  app = web.Application()")
    print('  app.router.add_get("/", beranda)')
    print('  app.router.add_get("/halo/{nama}", halo)')
    print("  web.run_app(app, port=8080)")


# =========================================================
# 5. Menjalankan server
# =========================================================
judul("5. Menjalankan Server")

if AIOHTTP_ADA and "--run" in sys.argv:
    print("Server aiohttp di http://127.0.0.1:8080")
    print("Coba: / , /halo/Andi , /tambah?a=2&b=3")
    web.run_app(buat_app(), host="127.0.0.1", port=8080)
elif AIOHTTP_ADA:
    print("Server tidak dijalankan otomatis.")
    print("Jalankan: python3 aiohttp.py --run")
else:
    print("Demo selesai tanpa server karena aiohttp belum terpasang.")
    print("Setelah terpasang:")
    print("  python3 aiohttp.py          # demo, tanpa server")
    print("  python3 aiohttp.py --run    # server di port 8080")


# =========================================================
# 6. Kesalahan umum
# =========================================================
judul("6. Kesalahan Umum")

# 6a. Fungsi async harus di-await / dijalankan dengan async runtime
async def contoh():
    await asyncio.sleep(0)
    return "selesai"


print("asyncio.run     :", asyncio.run(contoh()))
print("tanpa asyncio.run, coroutine tidak jalan dan hanya jadi objek coroutine")

# 6b. api call blocking (time.sleep) di dalam async -> jangan
async def contoh_salah():
    time.sleep(0.001)        # memblokir semua tugas lain
    return "blokir"

async def contoh_benar():
    await asyncio.sleep(0.001)   # menunggu tanpa memblokir
    return "non-blokir"


print("contoh_salah    :", asyncio.run(contoh_salah()))
print("contoh_benar    :", asyncio.run(contoh_benar()))
print("di async, pakai await asyncio.sleep(), bukan time.sleep()")
