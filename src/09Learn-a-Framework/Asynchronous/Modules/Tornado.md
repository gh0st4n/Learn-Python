# Tornado

**Tornado** adalah web server sekaligus framework web Python yang non-blocking. Awalnya dibuat untuk FriendFeed (dibeli Facebook pada 2009), lalu dirilis sebagai open source.

Tornado dirancang untuk banyak koneksi sekaligus. Sejak versi 6, Tornado berjalan di atas `asyncio`, jadi `async`/`await` bisa langsung dipakai di handler.

Contoh lengkap yang bisa langsung dijalankan ada di [Tornado.py](./Tornado.py). Materi sinkron dan asinkron ada di [../00INDEX.md](../00INDEX.md).

## Memasang Tornado

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install tornado
```

## Konsep Utama

| Konsep | Arti |
| --- | --- |
| `tornado.web.RequestHandler` | Class dasar handler, berisi method `get`/`post` |
| `tornado.web.Application` | Kumpulan route dan pengaturan |
| `app.listen(port)` | Jalankan server |
| `IOLoop` | Event loop (sekarang memakai asyncio) |
| `self.write(...)` | Kirim body respons |
| `self.get_argument("a")` | Baca query string atau form |
| `WebSocketHandler` | Handler untuk WebSocket |

## Handler: Class RequestHandler

Berbeda dengan Flask/Sanic yang memakai fungsi, Tornado memakai **class**. Setiap method HTTP jadi method class.

```python
# app.py
import tornado.web
import tornado.ioloop


class BerandaHandler(tornado.web.RequestHandler):
    def get(self):
        self.write("Halo dari Tornado!")


class HaloHandler(tornado.web.RequestHandler):
    def get(self, nama):
        self.write({"pesan": f"Halo, {nama}!"})


class TambahHandler(tornado.web.RequestHandler):
    def get(self):
        a = int(self.get_argument("a", "0"))
        b = int(self.get_argument("b", "0"))
        self.write({"hasil": a + b})


class SiswaHandler(tornado.web.RequestHandler):
    def post(self):
        nama = self.get_argument("nama", "")
        if not nama:
            self.set_status(400)
            self.write({"error": "nama wajib diisi"})
            return
        self.set_status(201)
        self.write({"nama": nama})


app = tornado.web.Application([
    (r"/", BerandaHandler),
    (r"/halo/(\w+)", HaloHandler),
    (r"/tambah", TambahHandler),
    (r"/siswa", SiswaHandler),
])

if __name__ == "__main__":
    app.listen(8888)
    tornado.ioloop.IOLoop.current().start()
```

Jalankan lalu buka <http://127.0.0.1:8888>.

| Di dalam handler | Fungsi |
| --- | --- |
| `get(self)` | Menangani permintaan GET |
| `post(self)` | Menangani permintaan POST |
| `self.write(data)` | Mengirim respons (dict otomatis jadi JSON) |
| `self.get_argument("a", default)` | Ambil parameter (query string / form) |
| `self.get_body_argument("nama")` | Ambil dari body form |
| `self.set_status(404)` | Atur kode status |
| `self.set_header(nama, nilai)` | Atur header |
| `self.redirect("/")` | Alihkan halaman |

## Routing

Route Tornado berupa daftar pasangan `(pola regex, class handler)`.

| Pola | Arti |
| --- | --- |
| `r"/"` | Halaman utama |
| `r"/halo/(\w+)"` | Satu segmen, dikirim sebagai argumen handler |
| `r"/siswa/(\d+)"` | Hanya angka |
| `r"/file/(.*)"` | Tangkap sisanya |

```python
class HaloHandler(tornado.web.RequestHandler):
    def get(self, nama):
        self.write({"pesan": f"Halo, {nama}!"})
```

Argumen regex `(\w+)` masuk ke parameter `nama` di `def get(self, nama)`.

## Handler Async

Tornado 6 berjalan di atas `asyncio`. Handler boleh `async def`.

```python
import asyncio


class HaloAsyncHandler(tornado.web.RequestHandler):
    async def get(self, nama):
        await asyncio.sleep(0)        # misal: panggil API atau database
        self.write({"pesan": f"Halo, {nama}!"})
```

Aturan sama seperti framework async lain: jangan memakai `time.sleep()` atau fungsi blocking lain di handler.

## Client HTTP Async

Tornado juga punya client HTTP async.

```python
from tornado.httpclient import AsyncHTTPClient


async def ambil(url):
    client = AsyncHTTPClient()
    resp = await client.fetch(url)
    return resp.code, resp.body
```

## WebSocket

Tornado punya dukungan WebSocket bawaan lewat `WebSocketHandler`.

```python
import tornado.websocket


class EchoWS(tornado.websocket.WebSocketHandler):
    def on_message(self, pesan):
        self.write_message("echo: " + pesan)


app = tornado.web.Application([
    (r"/ws", EchoWS),
])
```

| Method | Kapan jalan |
| --- | --- |
| `open(self)` | Saat koneksi dibuka |
| `on_message(self, pesan)` | Saat pesan masuk |
| `on_close(self)` | Saat koneksi ditutup |

## Struktur Proyek

```text
proyek/
├── app.py            # Application dan route
├── handlers.py       # class RequestHandler
├── templates/        # template HTML (opsional)
├── static/           # file statis
└── requirements.txt
```

## Kapan Pakai Tornado?

| Kebutuhan | Pilihan |
| --- | --- |
| WebSocket dan aplikasi real-time | Tornado |
| Server dan client async dalam satu framework | Tornado atau aiohttp |
| API async baru dengan dokumentasi otomatis | FastAPI |
| Framework async mirip Flask | Sanic |
| Web sinkron sederhana | Flask |

## Kesalahan yang Sering Terjadi

* **Handler ditulis sebagai fungsi biasa** → Tornado membutuhkan class turunan `RequestHandler`.
* **Lupa `self.write(...)`** → respons kosong. Tornado juga butuh `self.finish()` untuk mengakhiri (otomatis untuk method GET/POST biasa).
* **Memakai `time.sleep()` di handler** → memblokir semua request lain. Pakai `async def` + `await asyncio.sleep()`.
* **Lupa `IOLoop.current().start()`** → server listen tetapi program langsung selesai.
* **Salah jumlah grup regex dan argumen handler** → error di runtime. Samakan `(\w+)` dengan parameter `nama`.
* **Memakai `self.get_argument` untuk body JSON** → `get_argument` membaca query string/form. Untuk JSON, baca `self.request.body` lalu `json.loads`.
* **Mengira Tornado otomatis multi-proses** → satu proses dengan event loop. Untuk banyak core, jalankan beberapa proses atau pakai `tornado.process`.
* **Memakai Tornado dengan package blocking (database sinkron)** → handler tertahan. Cari versi async library-nya.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
