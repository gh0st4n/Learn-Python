"""
gevent.py — contoh kode untuk catatan src/09Learn-a-Framework/Asynchronous/Modules/gevent.md

Mencakup: greenlet, spawn, joinall, monkey patching, server WSGI
(pywsgi), dan perbandingan dengan threading.

gevent tidak wajib terpasang untuk menjalankan file ini. Jika belum
ada, demo memakai threading sebagai pembanding dan bagian gevent
menampilkan panduan.

Pasang dulu jika ingin mencoba gevent:
    python3 -m pip install gevent

Jalankan demo:
    python3 "src/09Learn-a-Framework/Asynchronous/Modules/gevent.py"
"""

import sys
import threading
import time


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 50)
    print(teks)
    print("=" * 50)


# =========================================================
# 0. Cek apakah gevent tersedia
# =========================================================
try:
    import gevent
    from gevent.pywsgi import WSGIServer

    GEVENT_ADA = True
except ImportError:
    GEVENT_ADA = False

print("gevent terpasang?", GEVENT_ADA)
if not GEVENT_ADA:
    print("Pasang dengan: python3 -m pip install gevent")


# =========================================================
# 1. Greenlet: tugas ringan yang berjalan bergantian
# =========================================================
judul("1. Greenlet dan spawn")

def tugas(nama, jeda):
    """Tugas biasa. Saat menunggu, greenlet lain jalan bergantian."""
    print(f"  mulai {nama}")
    gevent.sleep(jeda) if GEVENT_ADA else time.sleep(jeda)
    print(f"  selesai {nama}")
    return f"{nama} beres"


if GEVENT_ADA:
    # spawn = jalankan greenlet (tugas) tanpa menunggu selesai
    hijau1 = gevent.spawn(tugas, "greenlet-A", 0.02)
    hijau2 = gevent.spawn(tugas, "greenlet-B", 0.01)

    # join = tunggu sampai selesai
    gevent.joinall([hijau1, hijau2])
    print("nilai hasil     :", [hijau1.value, hijau2.value])
else:
    # Tanpa gevent: pakai thread sebagai pembanding konsep
    hasil = []
    threads = []
    for nama, jeda in [("thread-A", 0.02), ("thread-B", 0.01)]:
        t = threading.Thread(target=lambda n=nama, j=jeda: hasil.append(tugas(n, j)))
        t.start()
        threads.append(t)
    for t in threads:
        t.join()
    print("nilai hasil     :", hasil)
    print("gevent belum ada, memakai thread sebagai pembanding.")


# =========================================================
# 2. Menjalankan banyak tugas sekaligus
# =========================================================
judul("2. Banyak Tugas Sekaligus")

def kerja(nomor):
    if GEVENT_ADA:
        gevent.sleep(0.01)
    else:
        time.sleep(0.01)
    return nomor * 10


if GEVENT_ADA:
    pekerjaan = [gevent.spawn(kerja, i) for i in range(5)]
    gevent.joinall(pekerjaan)
    print("hasil           :", [p.value for p in pekerjaan])

    from gevent.pool import Pool

    pool = Pool(size=2)              # batasi 2 tugas bersamaan
    print("pool hasil      :", pool.map(kerja, range(5)))
else:
    print("gevent belum terpasang.")
    print("Kode aslinya:")
    print("  pekerjaan = [gevent.spawn(kerja, i) for i in range(5)]")
    print("  gevent.joinall(pekerjaan)")
    print("  print([p.value for p in pekerjaan])")


# =========================================================
# 3. Monkey patching
# =========================================================
judul("3. Monkey Patching")

print("Monkey patching menukar modul standar (socket, time, dll.)")
print("dengan versi non-blocking milik gevent.")
print()
print("Wajib di paling atas file, SEBELUM import lain:")
print("  from gevent import monkey")
print("  monkey.patch_all()")
print()
print("Setelah itu, kode sinkron seperti time.sleep/socket/requests")
print("otomatis berjalan bergantian (non-blocking).")
print()
print("Contoh urutan yang benar:")
print("  1) from gevent import monkey")
print("  2) monkey.patch_all()")
print("  3) import time, requests, ...")

# Cek apakah patch sudah aktif (hanya jika gevent ada dan dipatch)
if GEVENT_ADA:
    from gevent import monkey
    print("patch_all aktif? :", monkey.is_module_patched("time"))


# =========================================================
# 4. Server WSGI dengan gevent
# =========================================================
judul("4. Server WSGI (pywsgi)")

def aplikasi(environ, start_response):
    """Aplikasi WSGI biasa (sinkron), dijalankan gevent secara non-blocking."""
    path = environ.get("PATH_INFO", "/")
    if path == "/":
        body = b"Halo dari gevent!"
    elif path.startswith("/halo/"):
        body = f"Halo, {path.split('/')[-1]}!".encode()
    else:
        start_response("404 Not Found", [("Content-Type", "text/plain")])
        return [b"tidak ditemukan"]

    start_response("200 OK", [("Content-Type", "text/plain; charset=utf-8")])
    return [body]


if GEVENT_ADA:
    server = WSGIServer(("127.0.0.1", 8080), aplikasi)
    print("WSGIServer siap :", type(server).__name__)
    print("Jalankan server : python3 gevent.py --run")
else:
    print("gevent belum terpasang, server dilewati.")
    print("Struktur server:")
    print("  from gevent.pywsgi import WSGIServer")
    print('  server = WSGIServer(("127.0.0.1", 8080), aplikasi)')
    print("  server.serve_forever()")


# =========================================================
# 5. Menjalankan server
# =========================================================
judul("5. Menjalankan Server")

if GEVENT_ADA and "--run" in sys.argv:
    print("Server gevent di http://127.0.0.1:8080")
    WSGIServer(("127.0.0.1", 8080), aplikasi).serve_forever()
elif GEVENT_ADA:
    print("Server tidak dijalankan otomatis.")
    print("Jalankan: python3 gevent.py --run")
else:
    print("Demo selesai tanpa server karena gevent belum terpasang.")
    print("Setelah terpasang:")
    print("  python3 gevent.py          # demo, tanpa server")
    print("  python3 gevent.py --run    # server di port 8080")


# =========================================================
# 6. Perbandingan singkat
# =========================================================
judul("6. Perbandingan Singkat")

print("threading  : thread OS, kode sinkron, butuh kunci saat berbagi data")
print("asyncio    : async/await, satu thread, harus tulis kode async")
print("gevent     : greenlet + monkey patch, kode sinkron jadi non-blocking")
print()
print("gevent cocok saat: banyak koneksi jaringan, kode sinkron sudah ada")
print("gevent kurang cocok saat: hitungan CPU berat (tidak jadi lebih cepat)")
