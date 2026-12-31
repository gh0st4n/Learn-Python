"""
Flask.py — contoh kode untuk catatan src/09Learn-a-Framework/Asynchronous+Synchronous/Modules/Flask.md

Mencakup: route dan metode HTTP, variabel URL, request (query/form/
JSON), respons JSON, Blueprint, menjalankan server, dan perbandingan.

Flask tidak wajib terpasang untuk menjalankan file ini. Jika belum
ada, demo logika route dan request tetap jalan dan bagian Flask
menampilkan panduan.

Pasang dulu jika ingin mencoba server:
    python3 -m pip install flask

Jalankan demo:
    python3 "src/09Learn-a-Framework/Asynchronous+Synchronous/Modules/Flask.py"

Jalankan server (setelah Flask terpasang):
    python3 "src/09Learn-a-Framework/Asynchronous+Synchronous/Modules/Flask.py" --run
"""

import sys
import re


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 50)
    print(teks)
    print("=" * 50)


# =========================================================
# 0. Cek apakah Flask tersedia
# =========================================================
try:
    import flask

    FLASK_ADA = True
except ImportError:
    FLASK_ADA = False

print("Flask terpasang?", FLASK_ADA)
if FLASK_ADA:
    print("Versi Flask     :", flask.__version__)
else:
    print("Pasang dengan: python3 -m pip install flask")


# =========================================================
# 1. Logika route dan metode HTTP (tanpa Flask)
# =========================================================
judul("1. Route dan Metode HTTP")

siswa_db = [
    {"nama": "Andi", "kelas": "XI-A", "nilai": 82},
    {"nama": "Citra", "kelas": "XI-A", "nilai": 95},
]

def jalankan_route(metode, path, data_query=None):
    """Tiruan router Flask sederhana untuk demo."""
    if metode == "GET" and path == "/":
        return 200, {"pesan": "Halo dari Flask!"}
    if metode == "GET" and path == "/siswa":
        kelas = (data_query or {}).get("kelas")
        data = [s for s in siswa_db if kelas is None or s["kelas"] == kelas]
        return 200, {"jumlah": len(data), "siswa": data}
    if metode == "POST" and path == "/siswa":
        if not (data_query or {}).get("nama"):
            return 400, {"error": "nama wajib diisi"}
        return 201, {"pesan": "siswa ditambahkan", "nama": data_query["nama"]}
    return 404, {"error": "tidak ditemukan"}


print("GET  /        :", jalankan_route("GET", "/"))
print("GET  /siswa   :", jalankan_route("GET", "/siswa")[1]["jumlah"], "siswa")
print("GET  ?kelas   :", jalankan_route("GET", "/siswa", {"kelas": "XII-B"}))
print("POST /siswa   :", jalankan_route("POST", "/siswa", {"nama": "Budi"}))
print("POST kosong   :", jalankan_route("POST", "/siswa", {}))
print("GET  /salah   :", jalankan_route("GET", "/salah"))


# =========================================================
# 2. Variabel URL dan converter
# =========================================================
judul("2. Variabel URL")

print("Pola variabel URL di Flask:")
print('  /halo/<nama>          -> teks (string)')
print('  /siswa/<int:index>    -> angka bulat')
print('  /file/<path:nama>     -> boleh berisi garis miring')
print()

def cocok_int(pola, path):
    """Cek path angka, tiruan converter <int:...>."""
    m = re.fullmatch(pola, path)
    return int(m.group(1)) if m else None


print('cocok "/siswa/1"  ->', cocok_int(r"/siswa/(\d+)", "/siswa/1"))
print('cocok "/siswa/abc" ->', cocok_int(r"/siswa/(\d+)", "/siswa/abc"))


# =========================================================
# 3. Request: query, form, JSON
# =========================================================
judul("3. Request")

print("Di Flask tersedia:")
print("  request.args.get('kelas')    -> query string ?kelas=XI-A")
print("  request.form.get('nama')     -> data form POST")
print("  request.get_json()           -> body JSON")
print("  request.method               -> GET/POST/...")
print("  request.headers.get('X-Key') -> header")
print()
print("Respons:")
print("  jsonify(...)                 -> respons JSON")
print("  return 'teks', 201           -> body + status code")
print("  redirect(url_for('beranda')) -> alihkan halaman")
print("  abort(404)                   -> hentikan dengan error")


# =========================================================
# 4. Aplikasi Flask: route, Blueprint, error handler
# =========================================================
judul("4. Aplikasi Flask")

if FLASK_ADA:
    from flask import Flask, Blueprint, jsonify, redirect, request, url_for

    app = Flask(__name__)

    @app.route("/")
    def beranda():
        return jsonify({"pesan": "Halo dari Flask!"})

    @app.route("/halo/<nama>")
    def halo(nama):
        return jsonify({"pesan": f"Halo, {nama}!"})

    @app.route("/siswa")
    def daftar():
        kelas = request.args.get("kelas")
        data = [s for s in siswa_db if kelas is None or s["kelas"] == kelas]
        return jsonify({"jumlah": len(data), "siswa": data})

    @app.route("/siswa/<int:index>")
    def detail(index):
        if index < 0 or index >= len(siswa_db):
            return jsonify({"error": "tidak ditemukan"}), 404
        return jsonify(siswa_db[index])

    @app.route("/siswa", methods=["POST"])
    def tambah():
        data = request.get_json(silent=True) or {}
        if not data.get("nama"):
            return jsonify({"error": "nama wajib diisi"}), 400
        return jsonify({"nama": data["nama"]}), 201

    @app.route("/lama")
    def lama():
        return redirect(url_for("beranda"))

    @app.route("/api/lain")
    def api_lain():
        return jsonify({"dari": "Blueprint"})

    @app.errorhandler(404)
    def tidak_ditemukan(error):
        return jsonify({"error": "halaman tidak ditemukan"}), 404

    print("aplikasi dibuat :", app.name)
    print("daftar route    :", [r.rule for r in app.url_map.iter_rules()][:8])
else:
    print("Flask belum terpasang, aplikasi dilewati.")
    print("Struktur minimal:")
    print("  from flask import Flask, jsonify")
    print("  app = Flask(__name__)")
    print()
    print('  @app.route("/")')
    print("  def beranda():")
    print('      return jsonify({"pesan": "Halo dari Flask!"})')
    print()
    print("Pola Blueprint:")
    print('  bp = Blueprint("api", __name__, url_prefix="/api")')
    print('  @bp.route("/lain")')
    print("  def lain(): ...")
    print("  app.register_blueprint(bp)")
    print()
    print("Pola error handler:")
    print("  @app.errorhandler(404)")
    print("  def tidak_ditemukan(error):")
    print('      return jsonify({"error": "tidak ditemukan"}), 404')


# =========================================================
# 5. Struktur proyek
# =========================================================
judul("5. Struktur Proyek")

print("proyek/")
print("├── app.py atau run.py     # membuat app, mendaftarkan Blueprint")
print("├── routes/")
print("│   ├── __init__.py")
print("│   └── siswa.py           # Blueprint siswa")
print("├── templates/             # HTML (render_template)")
print("├── static/                # CSS, JS, gambar")
print("├── config.py              # konfigurasi")
print("├── requirements.txt")
print("└── tests/")


# =========================================================
# 6. Menjalankan server
# =========================================================
judul("6. Menjalankan Server")

if FLASK_ADA and "--run" in sys.argv:
    print("Server Flask di http://127.0.0.1:5000")
    app.run(host="127.0.0.1", port=5000, debug=True)
elif FLASK_ADA:
    print("Server tidak dijalankan otomatis.")
    print("Jalankan: python3 Flask.py --run")
else:
    print("Demo selesai tanpa server karena Flask belum terpasang.")
    print("Setelah terpasang:")
    print("  python3 Flask.py          # demo, tanpa server")
    print("  python3 Flask.py --run    # server di port 5000")
    print("  atau: flask --app nama_modul run --debug")


# =========================================================
# 7. Perbandingan singkat
# =========================================================
judul("7. Perbandingan Singkat")

print("Flask   : sinkron, minimalis, bebas pilih library")
print("Django  : lengkap, ORM + admin + auth bawaan")
print("FastAPI : async, validasi otomatis dari type hint")
print("Sanic   : async, mirip Flask, Blueprint")
print()
print("Flask cocok untuk: situs kecil, prototipe, belajar web")
