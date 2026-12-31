"""
Inheritance.py — contoh kode untuk catatan src/02OOP/Inheritance/Inheritance.md

Mencakup: class induk dan anak, method override, super(),
jenjang pewarisan, isinstance/issubclass, multiple inheritance
dan MRO, abstract base class, serta composition.

Jalankan dengan:
    python3 "src/02OOP/Inheritance/Inheritance.py"
"""

from abc import ABC, abstractmethod


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 46)
    print(teks)
    print("=" * 46)


# =========================================================
# 1. Class induk dan class anak
# =========================================================
judul("1. Class Induk dan Anak")

class Hewan:
    """Class induk (parent)."""

    def __init__(self, nama):
        self.nama = nama

    def suara(self):
        return "..."

    def info(self):
        return f"{self.nama}: {self.suara()}"


class Anjing(Hewan):
    """Class anak (child). Mewarisi semua method Hewan."""

    def suara(self):
        return "guk guk"


class Kucing(Hewan):
    def suara(self):
        return "meong"


rex = Anjing("Rex")
milo = Kucing("Milo")

print("Anjing.info()   :", rex.info())
print("Kucing.info()   :", milo.info())
print("rex.suara()     :", rex.suara())
print("rex adalah Hewan?", isinstance(rex, Hewan))    # True
print("rex adalah Anjing?", isinstance(rex, Anjing))  # True


# =========================================================
# 2. Override method dan super()
# =========================================================
judul("2. Override dan super()")

class HewanPelajar(Hewan):
    def __init__(self, nama, umur):
        super().__init__(nama)       # panggil __init__ induk
        self.umur = umur

    def info(self):
        # Ambil info() dari induk, lalu tambah data sendiri
        return f"{super().info()}, umur {self.umur} tahun"

    def suara(self):
        return "uhuk uhuk"


kakaktua = HewanPelajar("Kiki", 3)
print("info lengkap    :", kakaktua.info())
print("suara           :", kakaktua.suara())


# =========================================================
# 3. Jenjang pewarisan: cucu mewarisi anak
# =========================================================
judul("3. Jenjang Pewarisan")

class Kendaraan:
    def __init__(self, roda):
        self.roda = roda

    def jenis(self):
        return f"Kendaraan roda {self.roda}"


class Mobil(Kendaraan):
    def __init__(self, roda, merek):
        super().__init__(roda)
        self.merek = merek

    def jenis(self):
        return f"{super().jenis()}, merek {self.merek}"


class MobilListrik(Mobil):
    def __init__(self, merek, baterai):
        super().__init__(roda=4, merek=merek)
        self.baterai = baterai

    def jenis(self):
        return f"{super().jenis()}, baterai {self.baterai} kWh"


ev = MobilListrik("Nusantara EV", 40)
print("jenis()         :", ev.jenis())
print("roda            :", ev.roda)
print("merek           :", ev.merek)
print("baterai         :", ev.baterai)

# Semua induk ikut terhitung
print("isinstance Mobil?", isinstance(ev, Mobil))         # True
print("isinstance Kendaraan?", isinstance(ev, Kendaraan)) # True


# =========================================================
# 4. isinstance dan issubclass
# =========================================================
judul("4. isinstance dan issubclass")

print("issubclass(Anjing, Hewan) :", issubclass(Anjing, Hewan))     # True
print("issubclass(Hewan, Anjing) :", issubclass(Hewan, Anjing))     # False
print("isinstance('teks', Hewan)  :", isinstance("teks", Hewan))     # False


# =========================================================
# 5. Multiple inheritance dan MRO
# =========================================================
judul("5. Multiple Inheritance dan MRO")

class Terbang:
    def bergerak(self):
        return "terbang"


class Berenang:
    def bergerak(self):
        return "berenang"


class Bebek(Terbang, Berenang):
    """Tanpa method sendiri: Python memakai class pertama di MRO."""
    pass


bebek = Bebek()
print("bebek.bergerak():", bebek.bergerak())          # terbang (Terbang dulu)
print("Berenang juga   :", Berenang.bergerak(bebek))  # dipanggil manual
print("MRO             :", [c.__name__ for c in Bebek.__mro__])


# =========================================================
# 6. Abstract base class
# =========================================================
judul("6. Abstract Base Class")

class Bentuk(ABC):
    @abstractmethod
    def luas(self):
        """Wajib dibuat oleh class anak."""

    def info(self):
        return f"Luas = {self.luas()}"


class Persegi(Bentuk):
    def __init__(self, sisi):
        self.sisi = sisi

    def luas(self):
        return self.sisi ** 2


class Lingkaran(Bentuk):
    def __init__(self, r):
        self.r = r

    def luas(self):
        return round(3.14 * self.r ** 2, 2)


print("Persegi(4).info()   :", Persegi(4).info())
print("Lingkaran(7).info() :", Lingkaran(7).info())

try:
    Bentuk()                    # tidak bisa: abstract
except TypeError as e:
    print("Bentuk()            : TypeError ->", e)


# =========================================================
# 7. Composition: "punya" bukan "adalah"
# =========================================================
judul("7. Composition")

class Mesin:
    def nyalakan(self):
        return "mesin menyala"


class MobilKomposisi:
    def __init__(self, merek):
        self.merek = merek
        self.mesin = Mesin()          # Mobil punya Mesin

    def nyalakan(self):
        return f"{self.merek}: {self.mesin.nyalakan()}"


print("komposisi       :", MobilKomposisi("Avanza").nyalakan())


# =========================================================
# 8. Jebakan: lupa super().__init__
# =========================================================
judul("8. Jebakan super().__init__")

class Induk:
    def __init__(self, nama):
        self.nama = nama


class AnakLupa(Induk):
    def __init__(self, nama, umur):
        self.umur = umur             # super().__init__ tidak dipanggil


anak = AnakLupa("Andi", 20)
print("umur            :", anak.umur)
print("nama ada?       :", hasattr(anak, "nama"))     # False

try:
    print("nama            :", anak.nama)
except AttributeError as e:
    print("AttributeError  :", e)

# Benar: panggil super().__init__
