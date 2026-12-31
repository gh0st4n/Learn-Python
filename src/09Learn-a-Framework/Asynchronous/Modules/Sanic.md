# Sanic

**Sanic** adalah framework web dan server Python yang dirancang untuk kecepatan. Sanic memakai `async`/`await`: semua handler ditulis sebagai fungsi async sehingga bisa melayani banyak koneksi sekaligus.

Sanic mirip Flask (decorator route sederhana), tetapi berjalan di atas `uvloop` (event loop cepat) dan mendukung fitur modern seperti Blueprint, middleware, WebSocket, response streaming, dan server file statis bawaan.

Contoh lengkap yang bisa langsung dijalankan ada di [Sanic.py](./Sanic.py). Materi sinkron dan asinkron ada di [../00INDEX.md](../00INDEX.md).

## Memasang Sanic

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install sanic
```

## Konsep Utama

| Konsep | Arti |
| --- | --- |
| `Sanic("nama")` | Membuat aplikasi (nama wajib diisi) |
| `@app.get(path)` | Mendaftarkan route GET |
| `async def handler(request)` | Fungsi penerima request |
| `request.args` | Query string (`?a=2&b=3`) |
| `request.json` | Body JSON (untuk POST) |
| `response.text/json` | Mengembalikan respons |
| `Blueprint` | Mengelompokkan route |
| Middleware | Kode sebelum/sesudah handler |
| `app.run(...)` | Menjalankan server |

## Aplikasi Paling Kecil

```python
# app.py
from sanic import Sanic, response

app = Sanic("belajar_sanic")


@app.get("/")
async def beranda(request):
    return response.text("Halo dari Sanic!")


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000, debug=True)
```

Jalankan:

```bash
python3 app.py
```

Buka <http://127.0.0.1:8000>.

## Handler dan Parameter

```python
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
```

| Kebutuhan | Cara |
| --- | --- |
| Parameter URL | `@app.get("/halo/<nama>")` + argumen `nama` di handler |
| Query string | `request.args.get("a", 0)` |
| Respons teks | `response.text("...")` |
| Respons JSON | `response.json({...})` |
| Status lain | `status=404` |
| Body JSON (POST) | `request.json` |

Handler Sanic **wajib `async def`** dan harus mengembalikan respons.

## Request POST

```python
@app.post("/siswa")
async def tambah_siswa(request):
    data = request.json
    nama = data.get("nama")
    nilai = data.get("nilai")
    if not nama or nilai is None:
        return response.json({"error": "nama dan nilai wajib"}, status=400)
    return response.json({"nama": nama, "nilai": nilai}, status=201)
```

Coba di terminal:

```bash
curl -X POST http://127.0.0.1:8000/siswa \
  -H "Content-Type: application/json" \
  -d '{"nama": "Andi", "nilai": 80}'
```

## Blueprint: Kelompok Route

Blueprint memecah route ke beberapa file.

```python
# api_buku.py
from sanic import Blueprint, response

bp = Blueprint("buku", url_prefix="/buku")


@bp.get("/")
async def daftar_buku(request):
    return response.json({"buku": ["Belajar Python", "Struktur Data"]})
```

```python
# app.py
from sanic import Sanic
from api_buku import bp

app = Sanic("belajar_sanic")
app.blueprint(bp)          # route jadi /buku/
```

| Bagian | Arti |
| --- | --- |
| `Blueprint("buku", ...)` | Nama dan pengaturan grup route |
| `url_prefix="/buku"` | Awalan URL untuk semua route grup |
| `app.blueprint(bp)` | Mendaftarkan grup ke aplikasi |

## Middleware

Middleware adalah fungsi async yang berjalan sebelum atau sesudah handler.

```python
@app.middleware("request")
async def cek_token(request):
    # jalan sebelum handler
    if request.path != "/" and request.headers.get("X-Token") != "rahasia":
        from sanic import response as resp
        return resp.json({"error": "token salah"}, status=401)


@app.middleware("response")
async def tambah_header(request, response_data):
    response_data.headers["X-App"] = "belajar-sanic"
    return response_data
```

| Jenis | Kapan jalan | Argumen |
| --- | --- | --- |
| `"request"` | Sebelum handler | `request` |
| `"response"` | Sesudah handler | `request`, `response` |

Jika middleware `"request"` mengembalikan respons, handler tidak dijalankan.

## Static File

```python
app.static("/static", "./static")
```

File di folder `static/` bisa diakses lewat `/static/nama-file`.

## Menjalankan Server

```python
if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000, debug=True)
```

| Atribut | Fungsi |
| --- | --- |
| `host` | Alamat server |
| `port` | Port (default 8000) |
| `debug=True` | Reload otomatis saat kode berubah (jangan di produksi) |
| `workers=2` | Jumlah proses worker |

Menjalankan dengan perintah:

```bash
sanic app:app --host 127.0.0.1 --port 8000
```

## Struktur Proyek

```text
proyek/
├── app.py            # Sanic("..."), daftar Blueprint
├── api_buku.py       # Blueprint buku
├── middleware.py     # middleware
├── static/
└── requirements.txt
```

## Kapan Pakai Sanic?

| Kebutuhan | Pilihan |
| --- | --- |
| API async cepat dengan gaya mirip Flask | Sanic |
| API dengan validasi otomatis dan dokumentasi OpenAPI | FastAPI |
| Client dan server async dalam satu library | aiohttp |
| Web server sinkron sederhana | Flask |
| Web lengkap dengan admin dan database | Django |

## Kesalahan yang Sering Terjadi

* **Handler ditulis `def` biasa** → tidak bisa dijalankan sebagai async handler. Pakai `async def`.
* **Handler lupa `return`** → respons tidak dikirim dan Sanic memberi error.
* **Memakai `time.sleep()` di handler** → memblokir semua request lain. Pakai `await asyncio.sleep()`.
* **Mengira `Sanic()` tanpa nama valid di semua versi** → isi nama, misal `Sanic("belajar_sanic")`.
* **Blueprint lupa didaftarkan** → route `/buku/` menghasilkan 404. Panggil `app.blueprint(bp)`.
* **Middleware `"request"` mengembalikan None** → lanjut ke handler. Jangan lupa `return response` jika ingin menghentikan.
* **Debug mode di produksi** → reload otomatis membuka celah keamanan. Matikan di produksi.
* **Memasang Sanic tanpa venv** → versi package bercampur.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
