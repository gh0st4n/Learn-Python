# Flask

**Flask** adalah *micro web framework* Python. Disebut *microframework* karena Flask tidak memaksa database, form validation, atau komponen lain. Kita bebas memilih library tambahan sesuai kebutuhan proyek.

Flask kecil, mudah dipelajari, dan cocok untuk situs sederhana, prototipe, serta belajar cara kerja web.

Contoh lengkap yang bisa langsung dijalankan ada di [Flask.py](./Flask.py). Materi lain ada di [../00INDEX.md](../00INDEX.md).

## Memasang Flask

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install flask
```

## Aplikasi Paling Kecil

```python
# app.py
from flask import Flask

app = Flask(__name__)


@app.route("/")
def beranda():
    return "Halo dari Flask!"


if __name__ == "__main__":
    app.run(debug=True)
```

Jalankan lalu buka <http://127.0.0.1:5000>.

| Perintah | Fungsi |
| --- | --- |
| `python3 app.py` | Jalankan lewat `app.run()` |
| `flask --app app run --debug` | Jalankan lewat perintah `flask` |
| `flask --app app routes` | Lihat daftar route |

## Konsep Utama

| Konsep | Arti |
| --- | --- |
| `Flask(__name__)` | Objek aplikasi |
| `@app.route("/")` | Deklarasi route |
| `return ...` | Respons (teks, HTML, atau `jsonify`) |
| `request` | Data permintaan masuk |
| `Blueprint` | Pengelompokan route |
| `render_template` | Render file HTML |
| `url_for` | Membuat URL dari nama fungsi route |

## Route dan Metode HTTP

```python
from flask import request


@app.route("/siswa")
def daftar():
    return "Daftar siswa"


@app.route("/siswa", methods=["POST"])
def tambah():
    nama = request.form.get("nama")
    return f"Siswa {nama} ditambahkan", 201
```

| Metode | Fungsi umum |
| --- | --- |
| `GET` | Ambil halaman/data (default) |
| `POST` | Kirim/membuat data |
| `PUT` / `PATCH` | Ubah data |
| `DELETE` | Hapus data |

Default route Flask hanya menerima `GET`. Tambahkan `methods=[...]` untuk metode lain.

## Variabel URL

```python
@app.route("/halo/<nama>")
def halo(nama):
    return f"Halo, {nama}!"


@app.route("/siswa/<int:index>")
def detail(index):
    return f"Siswa ke-{index}"
```

| Converter | Arti | Contoh |
| --- | --- | --- |
| `<nama>` | Teks (default) | `/halo/Andi` |
| `<int:n>` | Angka bulat | `/siswa/1` |
| `<float:x>` | Angka desimal | `/nilai/8.5` |
| `<path:nama>` | Boleh berisi `/` | `/file/a/b.txt` |

Jika `/siswa/abc` memakai `<int:index>`, Flask membalas `404` otomatis.

## Request

```python
from flask import request


@app.route("/cari")
def cari():
    q = request.args.get("q", "")          # query string ?q=...
    return f"Mencari: {q}"


@app.route("/kirim", methods=["POST"])
def kirim():
    nama = request.form.get("nama", "")    # form
    data = request.get_json(silent=True)   # body JSON (None jika bukan JSON)
    return {"form": nama, "json": data}
```

| Cara baca | Sumber |
| --- | --- |
| `request.args.get("q")` | Query string `?q=...` |
| `request.form.get("nama")` | Form POST |
| `request.get_json()` | Body JSON |
| `request.headers.get("X-Key")` | Header |
| `request.method` | Metode HTTP |

## Respons

```python
from flask import jsonify, redirect, url_for, abort


@app.route("/api")
def api():
    return jsonify({"pesan": "Halo!"})              # respons JSON


@app.route("/baru", methods=["POST"])
def baru():
    return jsonify({"status": "dibuat"}), 201       # JSON + status


@app.route("/lama")
def lama():
    return redirect(url_for("beranda"))


@app.route("/rahasia")
def rahasia():
    abort(403)                                      # hentikan, kirim error
```

| Bentuk | Arti |
| --- | --- |
| `return "teks"` | Respons teks `200` |
| `return "teks", 201` | Teks + status code |
| `return jsonify(...)` | Respons JSON |
| `return jsonify(...), 404` | JSON + status code |
| `redirect(url)` | Alihkan halaman |
| `abort(404)` | Kembalikan error HTTP |

## Blueprint

**Blueprint** mengelompokkan route ke file terpisah, mirip modul.

```python
# routes/siswa.py
from flask import Blueprint, jsonify

bp = Blueprint("siswa", __name__, url_prefix="/api/siswa")


@bp.route("/")
def daftar():
    return jsonify({"siswa": []})
```

```python
# app.py
from flask import Flask
from routes.siswa import bp as siswa_bp

app = Flask(__name__)
app.register_blueprint(siswa_bp)
```

Semua route di `bp` mendapat awalan `/api/siswa`.

## Error Handler

```python
from flask import jsonify


@app.errorhandler(404)
def tidak_ditemukan(error):
    return jsonify({"error": "halaman tidak ditemukan"}), 404
```

## Template dan File Statis

```python
from flask import render_template


@app.route("/halaman")
def halaman():
    return render_template("halaman.html", nama="Andi")
```

- Template HTML ada di `templates/`, dirender dengan Jinja (`{{ nama }}`, `{% for ... %}`).
- File CSS/JS/gambar ada di `static/`, dipanggil dengan `url_for('static', filename='style.css')`.

## Struktur Proyek

```text
proyek/
├── app.py atau run.py     # membuat app, mendaftarkan Blueprint
├── routes/
│   ├── __init__.py
│   └── siswa.py           # Blueprint siswa
├── templates/             # HTML
├── static/                # CSS, JS, gambar
├── config.py              # konfigurasi
├── requirements.txt
└── tests/
```

## Sinkron dan Asinkron

Flask **sinkron** secara default. Akhir-akhir ini Flask juga mendukung view `async def`, tetapi ekosistemnya (database, ORM) kebanyakan sinkron. Untuk aplikasi async penuh, pilih FastAPI atau Sanic.

| Kebutuhan | Framework |
| --- | --- |
| Situs kecil, belajar, prototipe | Flask |
| API async modern | FastAPI |
| Situs lengkap dengan admin | Django |
| Async mirip Flask | Sanic |

## Kapan Pakai Flask?

| Kebutuhan | Pilihan |
| --- | --- |
| Prototipe API cepat | Flask |
| Situs kecil dengan beberapa halaman | Flask |
| Belajar request, route, template | Flask |
| Panel admin dan login siap pakai | Django |
| Validasi dan dokumentasi API otomatis | FastAPI |

## Kesalahan yang Sering Terjadi

* **Lupa `methods=["POST"]`** → route hanya menerima `GET`, request POST dibalas `405 Method Not Allowed`.
* **Mengembalikan `dict` di Flask lama** → Flask versi baru mendukung `return dict`, tetapi lebih aman pakai `jsonify(...)`.
* **`request.get_json()` tanpa body JSON** → error `415 Unsupported Media Type`. Pakai `silent=True` atau cek content type.
* **Lupa `template_folder` saat memisahkan app** → `TemplateNotFound`. Letakkan `templates/` di samping file app atau atur foldernya.
* **Menaruh `app.run(debug=True)` di produksi** → tidak aman. Pakai Gunicorn/uWSGI.
* **Menulis `SECRET_KEY` asal-asalan** → session tidak aman. Isi dari environment variable.
* **Route dengan trailing slash berbeda** → `/siswa` dan `/siswa/` dianggap beda; Flask mengalihkan otomatis, tetapi buat salah satu konsisten.
* **Import app membuat server ikut jalan** → bungkus `app.run()` dalam `if __name__ == "__main__":`.
* **Memakai variabel global untuk data pengguna** → tidak aman di banyak worker. Pakai database atau session.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
