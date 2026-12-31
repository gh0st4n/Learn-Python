"""
Django.py — contoh kode untuk catatan src/09Learn-a-Framework/Asynchronous+Synchronous/Modules/Django.md

Mencakup: logika model (validasi + method), logika view, routing
urls.py, query ala ORM (filter di Python), dan panduan menjalankan
proyek Django.

Django tidak wajib terpasang untuk menjalankan file ini. Jika belum
ada, demo logika model/view tetap jalan dan bagian Django
menampilkan panduan.

Pasang dulu jika ingin mencoba proyek Django:
    python3 -m pip install django

Jalankan demo:
    python3 "src/09Learn-a-Framework/Asynchronous+Synchronous/Modules/Django.py"
"""

import sys


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 50)
    print(teks)
    print("=" * 50)


# =========================================================
# 0. Cek apakah Django tersedia
# =========================================================
try:
    import django

    DJANGO_ADA = True
except ImportError:
    DJANGO_ADA = False

print("Django terpasang?", DJANGO_ADA)
if DJANGO_ADA:
    print("Versi Django    :", django.get_version())
else:
    print("Pasang dengan: python3 -m pip install django")


# =========================================================
# 1. Model: data + validasi + method
# =========================================================
judul("1. Model (logika murni)")

class Siswa:
    """Tiruan model Django: field dan method."""

    def __init__(self, nama, kelas, nilai):
        if not nama:
            raise ValueError("nama wajib diisi")
        if not 0 <= nilai <= 100:
            raise ValueError("nilai harus 0..100")
        self.nama = nama
        self.kelas = kelas
        self.nilai = nilai

    def predikat(self):
        if self.nilai >= 90:
            return "A"
        if self.nilai >= 75:
            return "B"
        if self.nilai >= 60:
            return "C"
        return "D"

    def __repr__(self):
        return f"Siswa(nama={self.nama!r}, kelas={self.kelas!r}, nilai={self.nilai})"


andi = Siswa("Andi", "XI-A", 82)
citra = Siswa("Citra", "XI-A", 95)

print("model Andi      :", andi)
print("predikat        :", andi.predikat())

try:
    Siswa("Dedi", "XI-A", 150)
except ValueError as e:
    print("validasi        :", e)


# =========================================================
# 2. View: terima request, kembalikan respons
# =========================================================
judul("2. View")

daftar = [andi, citra]

def view_daftar(parameters):
    """Tiruan view Django: terima parameter, kembalikan data respons."""
    kelas = parameters.get("kelas")
    data = [s for s in daftar if kelas is None or s.kelas == kelas]
    return {
        "jumlah": len(data),
        "siswa": [{"nama": s.nama, "nilai": s.nilai} for s in data],
    }


print("view semua      :", view_daftar({}))
print("view XI-A       :", view_daftar({"kelas": "XI-A"}))
print("view XII-B      :", view_daftar({"kelas": "XII-B"}))


# =========================================================
# 3. Routing: urls.py memetakan URL ke view
# =========================================================
judul("3. Routing (urls.py)")

print("Struktur urls.py Django:")
print("  from django.urls import path")
print("  from . import views")
print()
print("  urlpatterns = [")
print('      path("", views.beranda, name="beranda"),')
print('      path("siswa/", views.daftar_siswa, name="daftar_siswa"),')
print('      path("siswa/<int:pk>/", views.detail_siswa, name="detail_siswa"),')
print("  ]")
print()
print("Cara baca:")
print('  ""                  -> halaman utama')
print('  "siswa/"            -> daftar semua siswa')
print('  "siswa/<int:pk>/"   -> detail siswa dengan id angka')


# =========================================================
# 4. Query ala ORM: filter dan order
# =========================================================
judul("4. Query Ala ORM")

def filter_nilai_minimal(data, minimal):
    """Tiruan Siswa.objects.filter(nilai__gte=minimal)."""
    return [s for s in data if s.nilai >= minimal]


def urut_nilai_turun(data):
    """Tiruan Siswa.objects.order_by('-nilai')."""
    return sorted(data, key=lambda s: s.nilai, reverse=True)


print("nilai >= 90     :", [s.nama for s in filter_nilai_minimal(daftar, 90)])
print("urut nilai turun:", [s.nama for s in urut_nilai_turun(daftar)])
print()
print("Di Django aslinya:")
print("  Siswa.objects.filter(nilai__gte=90)")
print("  Siswa.objects.order_by('-nilai')")
print("  Siswa.objects.get(pk=1)")
print("  Siswa.objects.create(nama='Eka', kelas='XI-A', nilai=70)")


# =========================================================
# 5. Struktur proyek Django
# =========================================================
judul("5. Struktur Proyek")

print("Perintah awal:")
print("  python3 -m pip install django")
print("  django-admin startproject mysite")
print("  cd mysite")
print("  python3 manage.py startapp sekolah")
print("  python3 manage.py migrate")
print("  python3 manage.py runserver")
print()
print("Struktur file:")
print("  mysite/")
print("  ├── manage.py")
print("  ├── mysite/")
print("  │   ├── settings.py      # konfigurasi, INSTALLED_APPS, DATABASES")
print("  │   ├── urls.py          # routing utama")
print("  │   └── wsgi.py / asgi.py")
print("  └── sekolah/")
print("      ├── models.py        # definisi tabel")
print("      ├── views.py         # logika halaman")
print("      ├── urls.py          # routing app")
print("      ├── admin.py         # daftar di admin panel")
print("      ├── templates/       # HTML")
print("      └── migrations/")


# =========================================================
# 6. Model, View, URL, Template di Django
# =========================================================
judul("6. Pola MVT di Django")

print("M (Model)   : class Siswa(models.Model) di models.py")
print("V (View)    : fungsi/class di views.py menerima request")
print("T (Template): file HTML di templates/, diisi data view")
print("URL         : path() di urls.py memanggil view")


# =========================================================
# 7. Menjalankan proyek
# =========================================================
judul("7. Menjalankan Proyek")

if DJANGO_ADA:
    print("Django terpasang. Untuk mencoba:")
    print("  django-admin startproject mysite")
    print("  cd mysite && python3 manage.py runserver")
    print("Server default: http://127.0.0.1:8000")
else:
    print("Django belum terpasang, server tidak bisa dijalankan.")
    print("Setelah terpasang:")
    print("  django-admin startproject mysite")
    print("  cd mysite")
    print("  python3 manage.py migrate")
    print("  python3 manage.py runserver")
