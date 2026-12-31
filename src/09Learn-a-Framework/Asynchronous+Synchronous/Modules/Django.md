# Django

**Django** adalah framework web Python gratis dan open source. Django menganut pola **MVT** (*Model–View–Template*) dan sudah membawa hampir semua yang dibutuhkan aplikasi web: ORM database, panel admin, autentikasi, form, migrasi, dan keamanan dasar.

Django dikelola oleh Django Software Foundation. Karena lengkap, Django sering disebut *"batteries included"* (baterai sudah termasuk).

Contoh lengkap yang bisa langsung dijalankan ada di [Django.py](./Django.py). Materi sinkron dan asinkron ada di [../00INDEX.md](../00INDEX.md).

## Memasang Django

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install django
```

## Membuat Proyek

```bash
django-admin startproject mysite
cd mysite
python3 manage.py startapp sekolah
python3 manage.py migrate
python3 manage.py runserver
```

Buka <http://127.0.0.1:8000>.

| Perintah | Fungsi |
| --- | --- |
| `django-admin startproject nama` | Buat proyek baru |
| `manage.py startapp nama` | Buat app (modul fitur) |
| `manage.py migrate` | Jalankan migrasi database |
| `manage.py makemigrations` | Buat file migrasi dari perubahan model |
| `manage.py runserver` | Jalankan server pengembangan |
| `manage.py createsuperuser` | Buat akun admin |
| `manage.py shell` | Buka Python shell dengan konfigurasi Django |

## Struktur Proyek

```text
mysite/
├── manage.py
├── mysite/
│   ├── settings.py      # konfigurasi, INSTALLED_APPS, DATABASES
│   ├── urls.py          # routing utama
│   ├── wsgi.py
│   └── asgi.py
└── sekolah/
    ├── models.py        # definisi tabel
    ├── views.py         # logika halaman
    ├── urls.py          # routing app
    ├── admin.py         # daftar di admin panel
    ├── templates/
    └── migrations/
```

Daftarkan app di `settings.py`:

```python
INSTALLED_APPS = [
    # ... bawaan Django
    "sekolah",
]
```

## MVT: Model, View, Template

| Bagian | Tugas | File |
| --- | --- | --- |
| **Model** | Bentuk data dan aturan database | `models.py` |
| **View** | Menerima request, menyiapkan data | `views.py` |
| **Template** | Tampilan HTML | `templates/` |
| **URL** | Peta URL ke view | `urls.py` |

## Model dan ORM

**ORM** (*Object Relational Mapping*) membuat kita bisa memakai tabel database lewat class Python, tanpa menulis SQL manual.

```python
# sekolah/models.py
from django.db import models


class Siswa(models.Model):
    nama = models.CharField(max_length=100)
    kelas = models.CharField(max_length=20)
    nilai = models.IntegerField(default=0)

    def predikat(self):
        if self.nilai >= 90:
            return "A"
        if self.nilai >= 75:
            return "B"
        if self.nilai >= 60:
            return "C"
        return "D"

    def __str__(self):
        return f"{self.nama} ({self.kelas})"
```

Setelah mengubah `models.py`:

```bash
python3 manage.py makemigrations
python3 manage.py migrate
```

Query lewat ORM:

```python
from .models import Siswa

Siswa.objects.create(nama="Andi", kelas="XI-A", nilai=82)
Siswa.objects.all()
Siswa.objects.filter(nilai__gte=75)
Siswa.objects.get(pk=1)
Siswa.objects.order_by("-nilai")
Siswa.objects.filter(kelas="XI-A").count()
```

| Query | Arti |
| --- | --- |
| `all()` | Semua baris |
| `filter(...)` | Baris yang cocok |
| `get(pk=1)` | Satu baris, error jika tidak ada |
| `exclude(...)` | Bukan yang cocok |
| `order_by("-nilai")` | Urut menurun |
| `nilai__gte=75` | `nilai >= 75` |
| `nama__icontains="a"` | Nama mengandung `a` (tidak peka huruf) |

## View

View menerima `request` dan mengembalikan respons.

```python
# sekolah/views.py
from django.http import JsonResponse
from .models import Siswa


def beranda(request):
    return JsonResponse({"pesan": "Halo dari Django!"})


def daftar_siswa(request):
    siswa = Siswa.objects.all().values("nama", "kelas", "nilai")
    return JsonResponse({"jumlah": len(siswa), "siswa": list(siswa)})
```

Jika memakai template HTML:

```python
from django.shortcuts import render


def daftar_siswa(request):
    siswa = Siswa.objects.all()
    return render(request, "sekolah/daftar.html", {"siswa": siswa})
```

## Routing: urls.py

```python
# sekolah/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path("", views.beranda, name="beranda"),
    path("siswa/", views.daftar_siswa, name="daftar_siswa"),
    path("siswa/<int:pk>/", views.detail_siswa, name="detail_siswa"),
]
```

```python
# mysite/urls.py
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("sekolah/", include("sekolah.urls")),
]
```

| Bagian | Arti |
| --- | --- |
| `path("siswa/", view)` | URL statis |
| `path("siswa/<int:pk>/", view)` | Parameter `pk` bertipe int |
| `include("sekolah.urls")` | Gabungkan urls app |
| `name="daftar_siswa"` | Nama untuk `reverse()` di template/kode |

## Template

```html
<!-- sekolah/templates/sekolah/daftar.html -->
<h1>Daftar Siswa</h1>
<ul>
  {% for s in siswa %}
    <li>{{ s.nama }} - {{ s.nilai }} ({{ s.predikat }})</li>
  {% endfor %}
</ul>
```

| Tag | Fungsi |
| --- | --- |
| `{{ nilai }}` | Tampilkan variabel |
| `{% for x in data %}` | Loop |
| `{% if ... %}` | Percabangan |
| `{% extends "base.html" %}` | Warisi template induk |
| `{% url 'daftar_siswa' %}` | Buat URL dari nama route |

## Panel Admin

```python
# sekolah/admin.py
from django.contrib import admin
from .models import Siswa


@admin.register(Siswa)
class SiswaAdmin(admin.ModelAdmin):
    list_display = ("nama", "kelas", "nilai")
```

Akses di `/admin/` setelah membuat akun dengan `createsuperuser`. Panel admin berguna untuk mengelola data tanpa membuat halaman sendiri.

## Sinkron dan Asinkron di Django

Django sebagian besar **sinkron**. Sejak Django 3.1, view bisa ditulis `async def`, dan Django 4.1+ menambah dukungan async untuk beberapa bagian (ORM async lewat `async for`/`allasync`).

| Bagian | Sinkron | Asinkron |
| --- | --- | --- |
| View | Umum dipakai | `async def` didukung |
| ORM | `filter()`, `all()` | `async for`, `aget()`, `afilter()` |
| Request data | `request.POST`, `request.GET` | `await request.POST` di view async |

Untuk proyek baru yang butuh async berat, pertimbangkan FastAPI atau Sanic. Django cocok ketika butuh lengkap: admin, auth, ORM, migrasi.

## Django vs. Flask vs. FastAPI

| Aspek | Django | Flask | FastAPI |
| --- | --- | --- | --- |
| Gaya | Lengkap | Minimalis | Modern, async |
| ORM bawaan | Ya | Tidak | Tidak |
| Panel admin | Ya | Tidak | Tidak |
| Dokumentasi API | Perlu tambahan | Perlu tambahan | Otomatis |
| Cocok untuk | Situs lengkap | Proyek kecil | API JSON |

## Kapan Pakai Django?

| Kebutuhan | Pilihan |
| --- | --- |
| Situs dengan admin panel | Django |
| Aplikasi dengan login, database, form | Django |
| API JSON ringan | FastAPI / Flask |
| Dashboard grafik interaktif | Dash |
| Belajar CRUD dan database | Django |

## Kesalahan yang Sering Terjadi

* **Lupa `INSTALLED_APPS`** → model app tidak dikenali dan migrasi tidak jalan.
* **Lupa `makemigrations` / `migrate`** → tabel belum ada walaupun model sudah ditulis.
* **Mengubah model tanpa migrasi** → database dan kode tidak cocok, muncul error kolom tidak ada.
* **Lupa `include()` di `urls.py` utama** → route app tidak bisa diakses (404).
* **`get()` untuk data yang belum tentu ada** → `DoesNotExist`. Pakai `filter().first()` atau `try/except`.
* **Lupa `{% load static %}` untuk file statis** → file CSS/gambar tidak termuat.
* **Menaruh `SECRET_KEY` atau password database di kode dan commit ke git** → gunakan environment variable (`.env`).
* **Memakai `runserver` di produksi** → hanya server pengembangan. Pakai Gunicorn/uWSGI + Nginx.
* **Menulis query berat di loop template (N+1)** → pakai `select_related()` atau `prefetch_related()`.
* **Mengira semua view Django async** → default sinkron; `async def` bersifat opsional.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
