"""
Methods.py — contoh kode untuk catatan src/02OOP/Methods/Methods.md

Mencakup: instance method, classmethod, staticmethod, pemanggilan
lewat class vs instance, method chaining, overloading dengan default
argumen, helper method private dengan _, dan satu class berisi
ketiga jenis method.

Jalankan dengan:
    python3 "src/02OOP/Methods/Methods.py"
"""


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 46)
    print(teks)
    print("=" * 46)


# =========================================================
# 1. Instance method: self, mengakses data objek
# =========================================================
judul("1. Instance Method")

class Siswa:
    def __init__(self, nama, nilai):
        self.nama = nama
        self.nilai = nilai

    def info(self):
        """Pakai data objek lewat self."""
        return f"{self.nama}: {self.nilai}"

    def naikkan(self, tambahan):
        """Ubah data objek sendiri."""
        self.nilai += tambahan
        return self.nilai

    def lulus(self):
        """Method boleh memanggil method lain lewat self."""
        return self.nilai >= 75


andi = Siswa("Andi", 70)
print("info()          :", andi.info())
print("naikkan(10)     :", andi.naikkan(10))
print("lulus()         :", andi.lulus())
print("info() lagi     :", andi.info())


# =========================================================
# 2. Classmethod: cls, bekerja dengan class
# =========================================================
judul("2. Classmethod")

class Tanggal:
    def __init__(self, hari, bulan, tahun):
        self.hari = hari
        self.bulan = bulan
        self.tahun = tahun

    @classmethod
    def dari_string(cls, teks):
        """Factory: buat objek dari teks 'dd-mm-yyyy'."""
        hari, bulan, tahun = map(int, teks.split("-"))
        return cls(hari, bulan, tahun)      # cls = Tanggal

    @classmethod
    def hari_ini_contoh(cls):
        """Classmethod boleh memakai nama class lewat cls."""
        return cls(31, 12, 2026)

    def __str__(self):
        return f"{self.hari:02d}-{self.bulan:02d}-{self.tahun}"


t1 = Tanggal(17, 8, 2026)
t2 = Tanggal.dari_string("17-08-2026")
t3 = Tanggal.hari_ini_contoh()

print("t1              :", t1)
print("t2 dari string  :", t2)
print("t3              :", t3)
print("tipe t2         :", type(t2).__name__)


# =========================================================
# 3. Staticmethod: tidak butuh self atau cls
# =========================================================
judul("3. Staticmethod")

class Matematika:
    @staticmethod
    def tambah(a, b):
        return a + b

    @staticmethod
    def rata_rata(daftar):
        if not daftar:
            return 0
        return sum(daftar) / len(daftar)

    @staticmethod
    def validasi_skor(nilai):
        return 0 <= nilai <= 100


print("tambah(2, 3)    :", Matematika.tambah(2, 3))
print("rata_rata       :", Matematika.rata_rata([70, 80, 90]))
print("validasi(120)   :", Matematika.validasi_skor(120))


# =========================================================
# 4. Memanggil lewat class vs lewat instance
# =========================================================
judul("4. Panggil lewat Class vs Instance")

s = Siswa("Budi", 80)

print("lewat instance  :", s.info())
print("lewat class     :", Siswa.info(s))        # self diisi manual
print("classmethod     :", Tanggal.dari_string("01-01-2026"))
print("staticmethod    :", Matematika.tambah(1, 1))

# Classmethod dari instance juga boleh, tetapi tidak lazim
print("clsmethod via inst:", t1.dari_string("02-02-2026"))


# =========================================================
# 5. Method chaining: return self
# =========================================================
judul("5. Method Chaining")

class Pesan:
    def __init__(self):
        self.bagian = []

    def tambah(self, teks):
        self.bagian.append(teks)
        return self                  # kembalikan objek sendiri

    def akhir(self, tanda="!"):
        self.bagian.append(tanda)
        return self

    def hasil(self):
        return " ".join(self.bagian)


pesan = Pesan().tambah("Halo").tambah("dunia").akhir().hasil()
print("chaining        :", pesan)


# =========================================================
# 6. Overloading: Python pakai default argumen
# =========================================================
judul("6. Overloading dengan Default Argumen")

class Kalkulator:
    def tambah(self, a, b=0, c=0):
        """Tambah 2 atau 3 angka. Python tidak punya method overloading nama sama."""
        return a + b + c

    def sapa(self, nama="teman"):
        return f"Halo, {nama}"


kl = Kalkulator()
print("tambah(5)       :", kl.tambah(5))
print("tambah(5, 3)    :", kl.tambah(5, 3))
print("tambah(5, 3, 2) :", kl.tambah(5, 3, 2))
print("sapa()          :", kl.sapa())
print("sapa('Andi')    :", kl.sapa("Andi"))


# =========================================================
# 7. Helper method private dengan _
# =========================================================
judul("7. Helper Method Private")

class Laporan:
    def __init__(self, data):
        self.data = data

    def _rata_rata(self):
        """Helper internal. Tanda _ = jangan dipanggil dari luar."""
        return sum(self.data) / len(self.data) if self.data else 0

    def ringkas(self):
        return f"n={len(self.data)}, rata-rata={self._rata_rata():.1f}"


laporan = Laporan([70, 80, 90])
print("ringkas()       :", laporan.ringkas())
print("helper langsung :", laporan._rata_rata())   # jalan, tapi jangan


# =========================================================
# 8. Satu class dengan tiga jenis method
# =========================================================
judul("8. Tiga Jenis Method dalam Satu Class")

class Akun:
    platform = "BelajarPython"          # atribut class

    def __init__(self, username):
        self.username = username
        self.aktif = True

    # instance method: pakai data objek
    def nonaktifkan(self):
        self.aktif = False
        return f"{self.username} dinonaktifkan"

    # classmethod: pakai data class, sering sebagai factory
    @classmethod
    def buat_tamu(cls, nomor):
        return cls(f"tamu{nomor}")

    # staticmethod: aturan umum, tidak bergantung objek/class
    @staticmethod
    def validasi_username(nama):
        return len(nama) >= 3 and nama.isalnum()


akun = Akun("andi123")
tamu = Akun.buat_tamu(7)

print("akun            :", akun.username, "| platform:", akun.platform)
print("tamu            :", tamu.username, "| tipe:", type(tamu).__name__)
print("nonaktifkan     :", akun.nonaktifkan(), "| aktif:", akun.aktif)
print("valid 'ab'      :", Akun.validasi_username("ab"))
print("valid 'andi123' :", Akun.validasi_username("andi123"))
