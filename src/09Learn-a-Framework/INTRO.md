# Learn a Framework

**Framework** adalah kerangka kerja yang menyediakan banyak kode siap pakai untuk membangun aplikasi. Dengan framework, kamu fokus pada logika aplikasi, bukan menulis ulang hal rutin seperti routing URL, membaca request, atau mengelola database.

Contoh di Python: Django, Flask, dan FastAPI untuk aplikasi web.

## Framework vs. Library

| Aspek | Library | Framework |
| --- | --- | --- |
| Siapa yang mengatur alur | Kamu memanggil library | Framework memanggil kodemu |
| Contoh | `requests`, `pandas`, `json` | Django, Flask, FastAPI |
| Tugas framework | Menyediakan alat | Menyediakan struktur aplikasi |
| Kendali | Kamu | Framework |

*Memanggil library* = kodemu memanggil fungsi library.
*Memakai framework* = framework memanggil kodemu di titik yang sudah ditentukan (misal fungsi `view` saat ada request masuk). Pola ini disebut **inversion of control** (kendali dibalik).

## Kenapa Belajar Framework?

| Manfaat | Penjelasan |
| --- | --- |
| Hemat waktu | Routing, validasi, autentikasi sudah tersedia |
| Struktur jelas | Folder dan file punya pola yang dikenal |
| Keamanan dasar | Perlindungan CSRF, SQL injection, XSS sudah diurus |
| Dokumentasi dan komunitas | Banyak tutorial dan contoh |
| Dipakai industri | Banyak lowongan meminta framework web tertentu |

## Jenis Framework di Python

| Kebutuhan | Contoh framework |
| --- | --- |
| Web lengkap (admin, ORM, auth) | Django |
| Web kecil dan fleksibel | Flask |
| API modern dan cepat (async) | FastAPI |
| Web besar dengan banyak komponen | Pyramid |
| Web async dengan kontrol penuh | Starlette |
| CLI | Typer, Click |
| Machine learning | PyTorch, TensorFlow |
| Desktop | PyQt, Tkinter |
| Data dan tabel | Streamlit (dashboard) |

## Django, Flask, atau FastAPI?

| Aspek | Django | Flask | FastAPI |
| --- | --- | --- | --- |
| Gaya | "Batteries included" | Minimalis | Modern, async |
| Ukuran bawaan | Lengkap (ORM, admin, auth) | Kecil, tambah sendiri | Kecil, berbasis type hint |
| Cocok untuk | Aplikasi besar, CRUD, admin panel | Proyek kecil, API sederhana | API JSON, layanan microservice |
| Dokumentasi API | Perlu library tambahan | Perlu library tambahan | Otomatis (Swagger/OpenAPI) |
| Kurva belajar | Sedang–tinggi | Rendah | Rendah–sedang |

Mulai dengan **Flask** untuk memahami dasar web. Pilih **Django** jika butuh situs lengkap. Pilih **FastAPI** jika fokus membuat API JSON.

## Istilah Dasar Framework Web

| Istilah | Arti |
| --- | --- |
| Route | Alamat URL yang ditangani aplikasi |
| View / handler | Fungsi yang menangani request |
| Request | Data yang dikirim klien (browser/curl) |
| Response | Data yang dikirim balik ke klien |
| Middleware | Kode yang berjalan sebelum/sesudah setiap request |
| Template | File HTML yang diisi data (Jinja2, Django template) |
| ORM | Alat yang memetakan tabel database ke object Python |
| Migrasi | File perubahan skema database |
| Static file | CSS, JS, gambar |
| WSGI / ASGI | Standar yang menghubungkan server web dengan aplikasi Python |

## Contoh Paling Kecil (Flask)

Setelah `pip install flask`:

```python
# app.py
from flask import Flask

app = Flask(__name__)


@app.route("/")
def beranda():
    return "Halo dari Flask!"


@app.route("/halo/<nama>")
def halo(nama):
    return f"Halo, {nama}!"


# jalankan: python3 app.py
if __name__ == "__main__":
    app.run(debug=True)
```

Buka <http://127.0.0.1:5000> di browser.

## Frontend, Backend, dan API

| Istilah | Arti | Contoh |
| --- | --- | --- |
| Frontend | Bagian yang tampil di browser | HTML, CSS, JavaScript, React |
| Backend | Bagian di server | Django, Flask, FastAPI |
| API | Antarmuka untuk tukar data | JSON lewat HTTP |
| Full stack | Mengerjakan keduanya | Backend + frontend |

Framework Python umumnya bekerja di **backend**. Frontend memakai HTML/CSS/JS atau framework JavaScript.

## Synchronous vs. Asynchronous

Framework (dan kode) bisa bekerja dengan dua model:

| Model | Cara kerja | Contoh di Python |
| --- | --- | --- |
| **Sinkron** (*synchronous*) | Satu tugas selesai dulu, baru lanjut | Fungsi biasa, Flask klasik |
| **Asinkron** (*asynchronous*) | Tugas menunggu tanpa menghentikan yang lain | `async`/`await`, FastAPI |

Sinkron mudah dipahami. Asinkron berguna saat aplikasi banyak menunggu I/O (request luar, database, file) dan harus melayani banyak pengguna sekaligus. Materi lanjutan ada di folder `Synchronous`, `Asynchronous`, dan `Asynchronous+Synchronous`.

## Cara Belajar Framework

1. **Kuasai dasar Python dulu**: fungsi, class, module, exception, virtual environment.
2. **Pilih satu framework** sesuai tujuan. Jangan belajar tiga sekaligus.
3. **Ikuti tutorial resmi** (*official tutorial*), bukan blog lama.
4. **Buat satu proyek kecil**: daftar tugas, pencatat keuangan, URL shortener.
5. **Tambahkan fitur bertahap**: CRUD, validasi, database, autentikasi.
6. **Baca dokumentasi** saat butuh fitur baru, bukan menghafal.
7. **Pelajari test dan deployment** setelah aplikasi jalan.

## Alat yang Ikut Dipakai

| Alat | Fungsi |
| --- | --- |
| `venv` / `uv` | Lingkungan terisolasi untuk proyek |
| `pip` | Memasang framework |
| `.env` / `python-dotenv` | Menyimpan konfigurasi rahasia |
| Postman / `curl` | Menguji API |
| Git | Melacak perubahan kode |
| pytest | Menguji kode |
| Docker | Mengemas aplikasi agar jalan di mana saja |

## Kapan Pakai Framework?

| Kebutuhan | Pilihan |
| --- | --- |
| Aplikasi web dengan database dan admin | Django |
| Web kecil atau prototipe cepat | Flask |
| API JSON untuk aplikasi mobile/frontend | FastAPI |
| Skrip kecil sekali jalan | Tidak perlu framework |
| Belajar konsep OOP dan Python | Framework bisa jadi latihan besar |

## Kesalahan yang Sering Terjadi

* **Belajar framework sebelum dasar Python kuat** → fungsi, class, dan exception jadi membingungkan.
* **Mengira framework adalah bahasa baru** → tetap Python. Yang dipelajari adalah struktur dan aturannya.
* **Mencampur banyak framework di satu proyek** → dependensi bentrok dan bingung mana yang dipakai.
* **Memakai tutorial lama tanpa cek versi** → API framework bisa berubah. Cek dokumentasi versi terbaru.
* **Memasang framework tanpa venv** → versi proyek bercampur dengan Python sistem.
* **Langsung ingin "aplikasi lengkap"** → mulai dari satu halaman, satu route, satu tabel database.
* **Mengira belajar satu framework akan langsung bisa semua** → konsepnya mirip, tetapi tiap framework punya aturan sendiri.
* **Menaruh rahasia (password, API key) di kode** → pakai `.env` dan jangan commit ke git.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
