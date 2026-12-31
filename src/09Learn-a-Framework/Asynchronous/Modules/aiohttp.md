# aiohttp

**aiohttp** adalah library Python untuk HTTP asinkron. Dalam satu library ada dua hal:

1. **Client HTTP async** — mengirim permintaan ke situs/API tanpa menunggu satu per satu.
2. **Server web async** — membuat web server dengan `async`/`await`.

aiohttp memakai `asyncio` dan coroutine (`async def`). Cocok untuk aplikasi yang banyak menunggu I/O: mengambil banyak URL, memanggil banyak API, atau melayani banyak koneksi sekaligus.

Contoh lengkap yang bisa langsung dijalankan ada di [aiohttp.py](./aiohttp.py). Materi sinkron dan asinkron ada di [../00INDEX.md](../00INDEX.md).

## Memasang aiohttp

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install aiohttp
```

aiohttp bukan bagian standard library, jadi harus dipasang.

## Dasar async/await

Sebelum memakai aiohttp, pahami dua kata kunci ini:

| Kata kunci | Arti |
| --- | --- |
| `async def` | Mendefinisikan fungsi *coroutine* |
| `await` | Menunggu tugas async selesai **tanpa** memblokir tugas lain |
| `asyncio.run(...)` | Menjalankan coroutine dari kode biasa |
| `asyncio.gather(...)` | Menjalankan beberapa coroutine bersamaan |

```python
import asyncio


async def kirim_barang(nama, jeda):
    print("  mulai kirim", nama)
    await asyncio.sleep(jeda)
    print("  selesai kirim", nama)
    return f"{nama} terkirim"


async def demo():
    return await asyncio.gather(
        kirim_barang("paket-A", 0.02),
        kirim_barang("paket-B", 0.01),
    )


print(asyncio.run(demo()))
```

Kedua tugas berjalan bergantian selama menunggu: `paket-B` selesai lebih dulu karena jedanya lebih pendek.

## Client HTTP

```python
import aiohttp


async def ambil_teks(url):
    timeout = aiohttp.ClientTimeout(total=10)
    async with aiohttp.ClientSession(timeout=timeout) as session:
        async with session.get(url) as resp:
            return resp.status, await resp.text()
```

| Bagian | Arti |
| --- | --- |
| `aiohttp.ClientSession()` | Sesi HTTP, dibuat sekali untuk banyak request |
| `session.get(url)` | Permintaan GET (ada juga `post`, `put`, `delete`) |
| `resp.status` | Kode status HTTP (`200`, `404`, ...) |
| `await resp.text()` | Isi respons sebagai teks |
| `await resp.json()` | Isi respons sebagai dict/list (jika JSON) |
| `ClientTimeout(total=10)` | Batas waktu 10 detik |

Pakai `async with` agar sesi dan respons ditutup otomatis.

### Banyak Request Sekaligus

```python
async def ambil_semua(urls):
    tasks = [ambil_teks(url) for url in urls]
    return await asyncio.gather(*tasks)


urls = ["https://example.com", "https://example.org"]
print(asyncio.run(ambil_semua(urls)))
```

Dengan `gather`, semua URL diambil bersamaan. Waktu total mengikuti URL yang paling lambat, bukan jumlah semuanya.

### Request POST dengan JSON

```python
async with aiohttp.ClientSession() as session:
    async with session.post(
        "https://httpbin.org/post",
        json={"nama": "Andi", "nilai": 80},
    ) as resp:
        data = await resp.json()
        print(data["json"])
```

### Mengatur Header dan Parameter

```python
headers = {"User-Agent": "latihan-aiohttp/1.0"}
params = {"q": "python", "page": 1}

async with aiohttp.ClientSession(headers=headers) as session:
    async with session.get("https://example.com/cari", params=params) as resp:
        print(resp.url)       # URL lengkap dengan query string
```

## Server Web

```python
from aiohttp import web


async def beranda(request):
    return web.Response(text="Halo dari aiohttp!")


async def halo(request):
    nama = request.match_info["nama"]
    return web.json_response({"pesan": f"Halo, {nama}!"})


def buat_app():
    app = web.Application()
    app.router.add_get("/", beranda)
    app.router.add_get("/halo/{nama}", halo)
    return app


if __name__ == "__main__":
    web.run_app(buat_app(), port=8080)
```

| Bagian | Arti |
| --- | --- |
| `web.Application()` | Aplikasi web |
| `app.router.add_get(path, handler)` | Daftarkan route GET (ada `add_post`, `add_route`) |
| `handler(request)` | Fungsi async penerima `request` |
| `web.Response(text=...)` | Respons teks |
| `web.json_response({...})` | Respons JSON |
| `request.match_info["nama"]` | Parameter dari URL |
| `request.query.get("a", 0)` | Query string |
| `web.run_app(app, port=8080)` | Jalankan server |

Jalankan lalu buka:

```text
http://127.0.0.1:8080/
http://127.0.0.1:8080/halo/Andi
http://127.0.0.1:8080/tambah?a=2&b=3
```

## Struktur Proyek

```text
proyek/
├── app.py            # Application, route, handler
├── client.py         # pengambil data dari API
├── templates/
└── requirements.txt
```

## Kapan Pakai aiohttp?

| Kebutuhan | Pilihan |
| --- | --- |
| Mengambil banyak URL/API sekaligus | aiohttp client |
| Server async ringan tanpa framework besar | aiohttp server |
| API JSON dengan validasi otomatis | FastAPI |
| Web sinkron biasa | Flask / Django |
| Cukup satu permintaan HTTP sesekali | `requests` |

## Kesalahan yang Sering Terjadi

* **Memanggil fungsi `async def` tanpa `await`** → hasilnya objek coroutine, bukan nilai. Coroutine tidak jalan.
* **Menjalankan coroutine tanpa `asyncio.run`** (di kode biasa) → tidak ada yang jalan dan muncul peringatan.
* **Memakai `time.sleep()` di dalam `async def`** → memblokir semua tugas lain. Pakai `await asyncio.sleep()`.
* **Memakai `requests` di dalam coroutine** → juga memblokir. Di async, pakai client async (`aiohttp`).
* **Membuat `ClientSession` per request** → lambat dan boros. Buat satu sesi untuk banyak request.
* **Lupa `async with` pada sesi/respons** → koneksi tidak ditutup.
* **Lupa `await` pada `resp.text()` / `resp.json()`** → dapat objek coroutine, bukan isi.
* **Memakai `app.run` ala Flask** → aiohttp memakai `web.run_app` atau `asyncio.run`.
* **Handler bukan `async def`** → aiohttp mengharapkan coroutine.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
