"""
Pyramid.py — contoh kode untuk catatan src/09Learn-a-Framework/Synchronous/Modules/Pyramid.md

Mencakup: handler (view), routing sederhana, konfigurasi
Configurator, renderer JSON, dan cara menjalankan server.

Pyramid tidak wajib terpasang untuk menjalankan file ini. Jika belum
ada, file ini menampilkan panduan dan demo logika routing tanpa server.

Pasang dulu jika ingin menjalankan aplikasi:
    python3 -m pip install pyramid

Jalankan demo:
    python3 "src/09Learn-a-Framework/Synchronous/Modules/Pyramid.py"

Jalankan server (setelah Pyramid terpasang):
    python3 "src/09Learn-a-Framework/Synchronous/Modules/Pyramid.py" --run
"""

import json
import re
import sys


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 50)
    print(teks)
    print("=" * 50)


# =========================================================
# 0. Cek apakah Pyramid tersedia
# =========================================================
try:
    from pyramid.config import Configurator
    from pyramid.response import Response

    PYRAMID_ADA = True
except ImportError:
    PYRAMID_ADA = False

print("Pyramid terpasang?", PYRAMID_ADA)
if not PYRAMID_ADA:
    print("Pasang dengan: python3 -m pip install pyramid")


# =========================================================
# 1. View / handler: fungsi penerima request
# =========================================================
judul("1. View (Handler)")

def halo_view(request):
    """request.matchdict berisi parameter dari URL."""
    nama = request["matchdict"]["nama"]
    return {"pesan": f"Halo, {nama}!"}


def tambah_view(request):
    """request.GET berisi query string ?a=2&b=3."""
    a = int(request["GET"]["a"])
    b = int(request["GET"]["b"])
    return {"hasil": a + b}


def daftar_view(request):
    return {"pesan": "Ini halaman daftar", "versi": 1}


print("halo_view       :", halo_view({"matchdict": {"nama": "Andi"}}))
print("daftar_view     :", daftar_view({}))


# =========================================================
# 2. Router sederhana (meniru add_route)
# =========================================================
judul("2. Routing Sederhana (tanpa Pyramid)")

class Router:
    """Versi sederhana cara Pyramid mencocokkan URL ke view."""

    def __init__(self):
        self.rute = []

    def add_route(self, nama, pola, view):
        # {nama} jadi (?P<nama>[^/]+)
        regex = "^" + re.sub(r"\{(\w+)\}", r"(?P<\1>[^/]+)", pola) + "$"
        self.rute.append((nama, re.compile(regex), view))

    def resolve(self, path):
        for nama, regex, view in self.rute:
            cocok = regex.match(path)
            if cocok:
                return nama, view, cocok.groupdict()
        return None, None, {}


router = Router()
router.add_route("daftar", "/", daftar_view)
router.add_route("halo", "/halo/{nama}", halo_view)
router.add_route("tambah", "/tambah", tambah_view)

for path in ["/", "/halo/Andi", "/halo/Budi", "/tidak-ada"]:
    nama, view, params = router.resolve(path)
    if view is None:
        print(f"GET {path:15s} -> 404 tidak ditemukan")
    else:
        req = {"matchdict": params, "GET": {}}
        print(f"GET {path:15s} -> rute={nama:7s} view={view.__name__} hasil={view(req)}")


# =========================================================
# 3. Query string: GET
# =========================================================
judul("3. Query String (GET)")

print("tambah ?a=2&b=3 :", tambah_view({"GET": {"a": "2", "b": "3"}, "matchdict": {}}))
print("tambah ?a=10&b=5:", tambah_view({"GET": {"a": "10", "b": "5"}, "matchdict": {}}))


# =========================================================
# 4. Renderer JSON
# =========================================================
judul("4. Renderer JSON")

def render_json(data):
    """Pyramid punya renderer='json'. Ini versi manualnya."""
    return json.dumps(data, ensure_ascii=False)


respons = halo_view({"matchdict": {"nama": "Citra"}, "GET": {}})
print("data            :", respons)
print("json            :", render_json(respons))


# =========================================================
# 5. Konfigurasi aplikasi Pyramid
# =========================================================
judul("5. Konfigurasi Aplikasi (Configurator)")

def buat_app():
    """Susun aplikasi WSGI dengan Configurator."""
    with Configurator() as config:
        config.add_route("daftar", "/")
        config.add_view(daftar_view, route_name="daftar", renderer="json")

        config.add_route("halo", "/halo/{nama}")
        config.add_view(halo_view, route_name="halo", renderer="json")

        config.add_route("tambah", "/tambah")
        config.add_view(tambah_view, route_name="tambah", renderer="json")

        return config.make_wsgi_app()


if PYRAMID_ADA:
    app = buat_app()
    print("Aplikasi WSGI dibuat:", type(app).__name__)
    print("Jalankan server: python3 Pyramid.py --run")
else:
    print("Pyramid belum terpasang, konfigurasi dilewati.")
    print("Struktur aplikasinya:")
    print('  with Configurator() as config:')
    print('      config.add_route("halo", "/halo/{nama}")')
    print('      config.add_view(halo_view, route_name="halo", renderer="json")')
    print('      app = config.make_wsgi_app()')


# =========================================================
# 6. Menjalankan server
# =========================================================
judul("6. Menjalankan Server")

if PYRAMID_ADA and "--run" in sys.argv:
    from wsgiref.simple_server import make_server

    with make_server("127.0.0.1", 6543, app) as server:
        print("Server Pyramid di http://127.0.0.1:6543")
        print("Coba: / , /halo/Andi , /tambah?a=2&b=3")
        server.serve_forever()
elif PYRAMID_ADA:
    print("Server tidak dijalankan otomatis.")
    print("Jalankan: python3 Pyramid.py --run")
else:
    print("Demo selesai tanpa server karena Pyramid belum terpasang.")
    print("Setelah terpasang:")
    print("  python3 Pyramid.py          # demo, tanpa server")
    print("  python3 Pyramid.py --run    # server di port 6543")
