# Pyramid

**Pyramid** adalah framework web Python sinkron yang serbaguna. Pyramid dirancang untuk proyek kecil maupun besar: mulai dari aplikasi satu file sampai aplikasi dengan banyak komponen.

Slogannya: *start small, finish big, stay finished*. Pyramid tidak memaksa struktur tertentu; semua komponen dirakit lewat **Configurator**.

Contoh lengkap yang bisa langsung dijalankan ada di [Pyramid.py](./Pyramid.py). Materi sinkron ada di [../00INDEX.md](../00INDEX.md).

## Memasang Pyramid

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install pyramid
```

Untuk memulai proyek dari template, gunakan cookiecutter:

```bash
python3 -m pip install cookiecutter
cookiecutter gh:Pylons/pyramid-cookiecutter-starter
```

| Pilihan | Arti |
| --- | --- |
| `starter` | Proyek awal dengan halaman HTML (Jinja2) |
| `alchemy` | Proyek dengan SQLAlchemy + SQLite |

## Konsep Utama

| Konsep | Arti |
| --- | --- |
| **WSGI** | Standar antarmuka antara server web dan aplikasi Python |
| **Configurator** | Alat untuk merakit aplikasi (route, view, renderer) |
| **Route** | Pola URL, misal `/halo/{nama}` |
| **View** | Fungsi yang menerima `request` dan mengembalikan respons |
| **Renderer** | Pengubah hasil view menjadi respons (JSON, string, template) |
| **Request** | Objek berisi data permintaan (`matchdict`, `GET`, `POST`, dll.) |
| **Traversal** | Cara lain memetakan URL ke objek (selain route) |

## Aplikasi Paling Kecil

```python
# app.py
from wsgiref.simple_server import make_server
from pyramid.config import Configurator
from pyramid.response import Response


def halo(request):
    nama = request.matchdict["nama"]
    return Response(f"Halo, {nama}!")


if __name__ == "__main__":
    with Configurator() as config:
        config.add_route("halo", "/halo/{nama}")
        config.add_view(halo, route_name="halo")
        app = config.make_wsgi_app()

    with make_server("127.0.0.1", 6543, app) as server:
        print("Server di http://127.0.0.1:6543")
        server.serve_forever()
```

Jalankan:

```bash
python3 app.py
```

Buka <http://127.0.0.1:6543/halo/Andi>.

## View dan Request

View menerima objek `request` dan mengembalikan respons atau data.

```python
def halo_view(request):
    nama = request.matchdict["nama"]      # dari /halo/{nama}
    return {"pesan": f"Halo, {nama}!"}


def tambah_view(request):
    a = int(request.GET["a"])             # dari ?a=2&b=3
    b = int(request.GET["b"])
    return {"hasil": a + b}
```

| Akses | Isi | Contoh URL |
| --- | --- | --- |
| `request.matchdict["nama"]` | Parameter dari route | `/halo/Andi` |
| `request.GET["q"]` | Query string | `/cari?q=python` |
| `request.POST["nama"]` | Form yang dikirim | metode POST |
| `request.json_body` | Body JSON | API |

## Route dan View di Configurator

```python
with Configurator() as config:
    config.add_route("daftar", "/")
    config.add_view(daftar_view, route_name="daftar", renderer="json")

    config.add_route("halo", "/halo/{nama}")
    config.add_view(halo_view, route_name="halo", renderer="json")

    config.add_route("tambah", "/tambah")
    config.add_view(tambah_view, route_name="tambah", renderer="json")

    app = config.make_wsgi_app()
```

| Langkah | Kode |
| --- | --- |
| Daftarkan pola URL | `config.add_route(nama, pola)` |
| Hubungkan view ke route | `config.add_view(view, route_name=nama, renderer=...)` |
| Hasil akhir | `config.make_wsgi_app()` |

## Renderer

Renderer mengubah hasil view menjadi respons HTTP.

| Renderer | Hasil | Cocok untuk |
| --- | --- | --- |
| `"json"` | JSON | API |
| `"string"` | Teks biasa | Teks sederhana |
| `"jinja2"` | HTML dari template Jinja2 | Halaman web |
| Template bawaan | HTML | Proyek template |

Contoh dengan JSON:

```python
def halo_view(request):
    return {"pesan": f"Halo, {request.matchdict['nama']}!"}


config.add_view(halo_view, route_name="halo", renderer="json")
```

Respons di browser:

```json
{"pesan": "Halo, Andi!"}
```

Contoh dengan template Jinja2:

```python
config.include("pyramid_jinja2")
config.add_jinja2_renderer(".jinja2")
config.add_jinja2_search_path("templates")

config.add_view(halo_view, route_name="halo", renderer="halo.jinja2")
```

## Static File

```python
config.add_static_view(name="static", path="static")
```

File di folder `static/` bisa diakses lewat `/static/...`.

## Struktur Proyek

```text
proyek/
├── app.py            # Configurator dan route
├── views.py          # fungsi view
├── templates/
│   └── halo.jinja2
├── static/
│   └── style.css
└── tests/
    └── test_views.py
```

Pyramid tidak memaksa nama folder. Struktur di atas adalah kebiasaan umum.

## Alur Kerja

1. Buat venv dan pasang `pyramid`.
2. Tulis view yang menerima `request`.
3. Daftarkan route dan view di `Configurator`.
4. Jalankan server dengan `wsgiref` atau `waitress` (produksi).
5. Uji dengan browser atau `curl`.

```bash
curl http://127.0.0.1:6543/halo/Andi
curl "http://127.0.0.1:6543/tambah?a=2&b=3"
```

## Kapan Pakai Pyramid?

| Kebutuhan | Pilihan |
| --- | --- |
| Ingin framework fleksibel, tidak banyak aturan | Pyramid |
| API JSON sederhana | Flask atau FastAPI |
| Situs lengkap dengan admin | Django |
| Dashboard grafik interaktif | Dash |
| Belajar konsep routing dan WSGI | Pyramid |

## Kesalahan yang Sering Terjadi

* **Lupa `config.add_view`** → route ada, tetapi request menghasilkan 404.
* **Lupa `renderer="json"`** → view mengembalikan dict, padahal tanpa renderer JSON hasilnya error.
* **Nama route di `add_route` dan `route_name` berbeda** → view tidak terpasang pada route.
* **Mengira `matchdict` selalu ada** → hanya terisi jika pola route punya `{nama}`.
* **Mengembalikan `Response` tetapi memakai `renderer="json"`** → tidak error, tetapi tidak perlu dua-duanya. Pilih satu.
* **Menjalankan `wsgiref` di produksi** → server ini hanya untuk pengembangan. Pakai `waitress` atau Gunicorn.
* **Memasang template tanpa `config.include("pyramid_jinja2")`** → renderer Jinja2 tidak ditemukan.
* **Lupa venv** → versi package bercampur dengan Python sistem.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
