"""
Encapsulation.py — contoh kode untuk catatan src/02OOP/Encapsulation/Encapsulation.md

Mencakup: atribut publik, _protected, __private dan name mangling,
property getter, setter, deleter, property terhitung (computed),
dan validasi.

Jalankan dengan:
    python3 "src/02OOP/Encapsulation/Encapsulation.py"
"""


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 46)
    print(teks)
    print("=" * 46)


# =========================================================
# 1. Atribut publik: bebas diakses dari luar
# =========================================================
judul("1. Atribut Publik")

class RekeningPublik:
    def __init__(self, saldo):
        self.saldo = saldo           # publik, bisa diakses siapa saja


r = RekeningPublik(100_000)
print("saldo awal      :", r.saldo)

r.saldo = -500_000                  # tidak ada yang mencegah
print("saldo setelah diubah sembarang:", r.saldo)


# =========================================================
# 2. Protected _: kesepakatan "jangan disentuh dari luar"
# =========================================================
judul("2. Protected _")

class RekeningProtected:
    def __init__(self, saldo):
        self._saldo = saldo          # tanda _ = internal

    def saldo_aman(self):
        return self._saldo


rp = RekeningProtected(100_000)
print("baca via method :", rp.saldo_aman())
print("masih bisa diakses langsung:", rp._saldo)   # jalan, tapi melanggar kesepakatan


# =========================================================
# 3. Private __: name mangling
# =========================================================
judul("3. Private __ dan Name Mangling")

class RekeningPrivate:
    def __init__(self, saldo):
        self.__saldo = saldo         # __ = private (di-mangle)

    def saldo_aman(self):
        return self.__saldo


rpr = RekeningPrivate(100_000)
print("via method      :", rpr.saldo_aman())

# Atribut __saldo berubah nama jadi _RekeningPrivate__saldo
print("atribut asli ada?", hasattr(rpr, "__saldo"))               # False
print("nama mangle     :", [n for n in rpr.__dict__])             # _RekeningPrivate__saldo
print("masih bisa dipaksa:", rpr._RekeningPrivate__saldo)         # jalan, tapi jangan
print("dir (filter __) :", [n for n in dir(rpr) if n.startswith("_Rekening")])


# =========================================================
# 4. Property: akses seperti atribut, jalan seperti method
# =========================================================
judul("4. Property Getter")

class Rekening:
    def __init__(self, saldo=0):
        self._saldo = saldo

    def setor(self, jumlah):
        if jumlah <= 0:
            raise ValueError("jumlah setor harus positif")
        self._saldo += jumlah

    def tarik(self, jumlah):
        if jumlah <= 0:
            raise ValueError("jumlah tarik harus positif")
        if jumlah > self._saldo:
            raise ValueError("saldo tidak cukup")
        self._saldo -= jumlah

    @property
    def saldo(self):
        """Baca saldo tanpa tanda kurung. Tidak ada setter -> read-only."""
        return self._saldo


rek = Rekening()
rek.setor(100_000)
print("rek.saldo       :", rek.saldo)
rek.tarik(40_000)
print("setelah tarik   :", rek.saldo)

try:
    rek.saldo = 999_999              # tidak bisa: read-only
except AttributeError as e:
    print("set langsung    : AttributeError ->", e)


# =========================================================
# 5. Property setter dengan validasi
# =========================================================
judul("5. Property Setter")

class Nilai:
    def __init__(self, nama, skor):
        self.nama = nama
        self.skor = skor             # lewat setter, jadi divalidasi

    @property
    def skor(self):
        return self._skor

    @skor.setter
    def skor(self, nilai):
        if not isinstance(nilai, (int, float)):
            raise TypeError("skor harus angka")
        if not 0 <= nilai <= 100:
            raise ValueError("skor harus 0 sampai 100")
        self._skor = nilai


n = Nilai("Andi", 80)
print("skor awal       :", n.skor)
n.skor = 95
print("skor baru       :", n.skor)

try:
    n.skor = 150
except ValueError as e:
    print("ditolak         :", e)

try:
    n.skor = "A"
except TypeError as e:
    print("tipe salah      :", e)


# =========================================================
# 6. Property terhitung (computed)
# =========================================================
judul("6. Property Terhitung")

class PersegiPanjang:
    def __init__(self, panjang, lebar):
        self.panjang = panjang
        self.lebar = lebar

    @property
    def luas(self):
        """Dihitung saat diminta, bukan disimpan."""
        return self.panjang * self.lebar

    @property
    def keliling(self):
        return 2 * (self.panjang + self.lebar)


pp = PersegiPanjang(5, 3)
print("luas            :", pp.luas)        # 15
print("keliling        :", pp.keliling)    # 16

pp.panjang = 10
print("setelah ubah    :", pp.luas)        # 30, otomatis ikut


# =========================================================
# 7. Property deleter
# =========================================================
judul("7. Property Deleter")

class Suhu:
    def __init__(self):
        self._riwayat = []

    @property
    def riwayat(self):
        return list(self._riwayat)       # salinan, aman dari luar

    @riwayat.setter
    def riwayat(self, nilai):
        self._riwayat.append(nilai)

    @riwayat.deleter
    def riwayat(self):
        self._riwayat.clear()


s = Suhu()
s.riwayat = 30
s.riwayat = 32
print("riwayat         :", s.riwayat)

del s.riwayat
print("setelah del     :", s.riwayat)


# =========================================================
# 8. Pola aman: method bukan sekadar getter/setter
# =========================================================
judul("8. Pola Aman")

class Keranjang:
    def __init__(self):
        self._items = []

    def tambah(self, nama, jumlah=1):
        if jumlah <= 0:
            raise ValueError("jumlah harus positif")
        self._items.append({"nama": nama, "jumlah": jumlah})

    def lihat(self):
        return [dict(item) for item in self._items]    # salinan dangkal

    @property
    def total_item(self):
        return sum(item["jumlah"] for item in self._items)


k = Keranjang()
k.tambah("apel", 3)
k.tambah("jeruk", 2)
print("isi             :", k.lihat())
print("total item      :", k.total_item)

# Mengubah hasil lihat() tidak mempengaruhi isi asli
salinan = k.lihat()
salinan[0]["jumlah"] = 999
print("setelah ubah salinan:", k.lihat())
