# Daftar Isi — Learn a Framework

Urutan materi di folder ini mengikuti [roadmap.sh/python](https://roadmap.sh/python). Baca dari atas ke bawah.

## 00. Pengantar

* [Learn a Framework](./00INTRO.md) — Pengenalan framework, framework vs library, jenis, dan cara belajar.

## 01. Sinkron dan Asinkron

* [Synchronous INDEX](./Synchronous/00INDEX.md) — Daftar isi framework web sinkron.
  * [Plotly Dash](./Synchronous/Modules/Plotly-Dash.md) — Dashboard interaktif dengan Plotly Dash: layout, komponen, callback.
    * [CODE](./Synchronous/Modules/Plotly-Dash.py) — Contoh kode Plotly Dash.
  * [Pyramid](./Synchronous/Modules/Pyramid.md) — Framework web sinkron: Configurator, route, view, dan renderer.
    * [CODE](./Synchronous/Modules/Pyramid.py) — Contoh kode Pyramid.

* [Asynchronous INDEX](./Asynchronous/00INDEX.md) — Daftar isi framework web asinkron.
  * [aiohttp](./Asynchronous/Modules/aiohttp.md) — Client HTTP dan server web async dengan `async`/`await`.
    * [CODE](./Asynchronous/Modules/aiohttp.py) — Contoh kode aiohttp.
  * [Sanic](./Asynchronous/Modules/Sanic.md) — Framework web async: handler `async`, Blueprint, middleware, dan server cepat.
    * [CODE](./Asynchronous/Modules/Sanic.py) — Contoh kode Sanic.
  * [Tornado](./Asynchronous/Modules/Tornado.md) — Server dan framework async: `RequestHandler`, routing, dan WebSocket.
    * [CODE](./Asynchronous/Modules/Tornado.py) — Contoh kode Tornado.
  * [gevent](./Asynchronous/Modules/gevent.md) — Concurrency dengan greenlet, monkey patching, dan server WSGI.
    * [CODE](./Asynchronous/Modules/gevent.py) — Contoh kode gevent.

* [Asynchronous+Synchronous INDEX](./Asynchronous+Synchronous/00INDEX.md) — Daftar isi framework yang mendukung sinkron dan asinkron.
  * [Django](./Asynchronous+Synchronous/Modules/Django.md) — Framework lengkap: MVT, ORM, admin, template, dan dukungan async.
    * [CODE](./Asynchronous+Synchronous/Modules/Django.py) — Contoh kode Django.
  * [FastAPI](./Asynchronous+Synchronous/Modules/FastAPI.md) — API async modern: Pydantic, `HTTPException`, dan dokumentasi otomatis.
    * [CODE](./Asynchronous+Synchronous/Modules/FastAPI.py) — Contoh kode FastAPI.
  * [Flask](./Asynchronous+Synchronous/Modules/Flask.md) — Framework sinkron minimalis: route, request, `jsonify`, Blueprint, dan error handler.
    * [CODE](./Asynchronous+Synchronous/Modules/Flask.py) — Contoh kode Flask.

## Cara Memakai Daftar Ini

1. Baca catatan `00INTRO.md` dari awal sampai akhir.
2. Praktikkan contoh Flask kecil di dalam venv proyek.
3. Pilih satu framework dan mulai satu proyek kecil.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
