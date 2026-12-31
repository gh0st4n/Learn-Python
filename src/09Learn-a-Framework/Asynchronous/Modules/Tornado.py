"""
Tornado.py — contoh kode untuk catatan src/09Learn-a-Framework/Asynchronous/Modules/Tornado.md

Mencakup: RequestHandler (get/post), routing Application,
handler async, WebSocket, dan cara menjalankan server.

Tornado tidak wajib terpasang untuk menjalankan file ini. Jika belum
ada, demo logika handler tetap jalan dan bagian Tornado menampilkan
panduan.

Pasang dulu jika ingin mencoba server:
    python3 -m pip install tornado

Jalankan demo:
    python3 "src/09Learn-a-Framework/Asynchronous/Modules/Tornado.py"

Jalankan server (setelah Tornado terpasang):
    python3 "src/09Learn-a-Framework/Asynchronous/Modules/Tornado.py" --run
"""

import asyncio
import sys


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 50)
    print(teks)
    print("=" * 50)


# =========================================================
# 0. Cek apakah Tornado tersedia
# =========================================================
try:
    import tornado.web
    import tornado.ioloop

    TORNADO_ADA = True
except ImportError:
    TORNADO_ADA = False

print("Tornado terpasang?", TORNADO_ADA)
if not TORNADO_ADA:
    print("Pasang dengan: python3 -m pip install tornado")


# =========================================================
# 1. Logika handler: fungsi murni (tanpa Tornado)
# =========================================================
judul("1. Logika Handler")

def pesan_halo(nama):
    return {"pesan": f"Halo, {nama}!"}


def hitung_tambah(a, b):
    return {"hasil": a + b}


async def handler_async(nama):
    """Handler async: await menunggu tanpa memblokir request lain."""
    await asyncio.sleep(0)
    return pesan_halo(nama)


print("halo Andi       :", pesan_halo("Andi"))
print("tambah 2 + 3    :", hitung_tambah(2, 3))
print("handler async   :", asyncio.run(handler_async("Budi")))


# =========================================================
# 2. RequestHandler: class dengan method get/post
# =========================================================
judul("2. RequestHandler")

if TORNADO_ADA:
    class BerandaHandler(tornado.web.RequestHandler):
        def get(self):
            self.write("Halo dari Tornado!")

    class HaloHandler(tornado.web.RequestHandler):
        def get(self, nama):
            self.set_header("Content-Type", "application/json; charset=utf-8")
            self.write(pesan_halo(nama))

    class TambahHandler(tornado.web.RequestHandler):
        def get(self):
            a = int(self.get_argument("a", "0"))
            b = int(self.get_argument("b", "0"))
            self.write(hitung_tambah(a, b))

    class SiswaHandler(tornado.web.RequestHandler):
        def post(self):
            nama = self.get_argument("nama", "")
            nilai = self.get_argument("nilai", "0")
            if not nama:
                self.set_status(400)
                self.write({"error": "nama wajib diisi"})
                return
            self.set_status(201)
            self.write({"nama": nama, "nilai": int(nilai)})

    print("handler dibuat  : BerandaHandler, HaloHandler, TambahHandler, SiswaHandler")
else:
    print("Tornado belum terpasang, class handler dilewati.")
    print("Struktur handler:")
    print("  class HaloHandler(tornado.web.RequestHandler):")
    print("      def get(self, nama):")
    print('          self.write({"pesan": f"Halo, {nama}!"})')
    print()
    print("  get(self)             -> menangani GET")
    print("  post(self)            -> menangani POST")
    print("  self.write(data)      -> mengirim body respons")
    print('  self.get_argument("a") -> query string ?a=...')
    print("  self.set_status(404)  -> atur kode status")


# =========================================================
# 3. Routing dan Application
# =========================================================
judul("3. Routing dan Application")

print("Routing Tornado memakai daftar (pola, handler):")
print("  app = tornado.web.Application([")
print('      (r"/", BerandaHandler),')
print('      (r"/halo/(\\w+)", HaloHandler),')
print('      (r"/tambah", TambahHandler),')
print('      (r"/siswa", SiswaHandler),')
print("  ])")
print("  app.listen(8888)")

if TORNADO_ADA:
    app = tornado.web.Application([
        (r"/", BerandaHandler),
        (r"/halo/(\w+)", HaloHandler),
        (r"/tambah", TambahHandler),
        (r"/siswa", SiswaHandler),
    ])
    print("aplikasi dibuat :", type(app).__name__)
    print("Jumlah route    :", len(app.wildcard_router.rules))


# =========================================================
# 4. Async handler
# =========================================================
judul("4. Async Handler")

print("Handler Tornado boleh async def:")
print("  class HaloAsyncHandler(tornado.web.RequestHandler):")
print("      async def get(self, nama):")
print("          await asyncio.sleep(0)      # operasi async lain")
print("          self.write(f'Halo, {nama}!')")
print()
print("Tornado 6 berjalan di atas asyncio, jadi async/await bisa langsung dipakai.")

if TORNADO_ADA:
    class HaloAsyncHandler(tornado.web.RequestHandler):
        async def get(self, nama):
            hasil = await handler_async(nama)
            self.write(hasil)

    print("HaloAsyncHandler siap.")


# =========================================================
# 5. WebSocket (ringkas)
# =========================================================
judul("5. WebSocket")

print("Tornado punya WebSocketHandler:")
print("  class EchoWS(tornado.websocket.WebSocketHandler):")
print("      def on_message(self, pesan):")
print("          self.write_message('echo: ' + pesan)")
print()
print("  app = tornado.web.Application([(r'/ws', EchoWS)])")

if TORNADO_ADA:
    import tornado.websocket

    class EchoWS(tornado.websocket.WebSocketHandler):
        def on_message(self, pesan):
            self.write_message("echo: " + pesan)

    print("EchoWS siap. Tambahkan ke Application dengan pola r'/ws'.")


# =========================================================
# 6. Menjalankan server
# =========================================================
judul("6. Menjalankan Server")

if TORNADO_ADA and "--run" in sys.argv:
    print("Server Tornado di http://127.0.0.1:8888")
    print("Coba: / , /halo/Andi , /tambah?a=2&b=3")
    app.listen(8888)
    tornado.ioloop.IOLoop.current().start()
elif TORNADO_ADA:
    print("Server tidak dijalankan otomatis.")
    print("Jalankan: python3 Tornado.py --run")
else:
    print("Demo selesai tanpa server karena Tornado belum terpasang.")
    print("Setelah terpasang:")
    print("  python3 Tornado.py          # demo, tanpa server")
    print("  python3 Tornado.py --run    # server di port 8888")


# =========================================================
# 7. Perbandingan singkat
# =========================================================
judul("7. Perbandingan Singkat")

print("Tornado  : server + framework async, RequestHandler, WebSocket bawaan")
print("Sanic    : async, mirip Flask, Blueprint")
print("aiohttp  : async, client + server")
print("FastAPI  : async, validasi otomatis dari type hint")
print("Flask    : sinkron, sederhana")
print()
print("Tornado cocok untuk: WebSocket, aplikasi real-time, server async lama")
