"""
02HashMaps.py — contoh kode untuk catatan src/01Data&Algorithm/02HashMaps.md

Mencakup: dict Python, fungsi hash, HashMap buatan sendiri
(separate chaining), collision, resize/rehash, hitung frekuensi,
dan perbandingan kecepatan dict vs list.

Jalankan dengan:
    python3 "src/01Data&Algorithm/02HashMaps.py"
"""

from time import perf_counter


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 46)
    print(teks)
    print("=" * 46)


# =========================================================
# 1. HashMap bawaan Python: dict
# =========================================================
judul("1. HashMap Bawaan Python: dict")

nilai = {"Andi": 80, "Budi": 75, "Citra": 90}

print("dict         :", nilai)
print("nilai['Budi']:", nilai["Budi"])          # 75, O(1)
print("nilai.get('Dedi'):", nilai.get("Dedi"))  # None, tidak error
print("'Citra' in   :", "Citra" in nilai)       # True

nilai["Dedi"] = 85          # tambah kunci baru
nilai["Budi"] = 78          # perbarui nilai
print("setelah update:", nilai)

del nilai["Andi"]           # hapus pasangan
print("hapus Andi   :", nilai)
print("jumlah kunci :", len(nilai))


# =========================================================
# 2. Fungsi hash: kunci diubah jadi indeks bucket
# =========================================================
judul("2. Fungsi Hash")

# Untuk int, hash(x) == x. Untuk str, hash() berbeda tiap proses.
print("hash(10)     :", hash(10))            # 10
print("hash(14)     :", hash(14))            # 14
print("hash('Andi') :", hash("Andi"))        # berubah tiap run (hash randomization)

ukuran = 4
for k in [10, 14, 18]:
    print(f"bucket {k:2d} -> {hash(k) % ukuran}")   # 10 % 4 = 2, 14 % 4 = 2 -> tabrakan


# =========================================================
# 3. HashMap buatan sendiri: bucket + separate chaining
# =========================================================
judul("3. HashMap Buatan Sendiri")


class HashMap:
    """HashMap sederhana. Kunci dipetakan ke bucket, tabrakan dirantai."""

    def __init__(self, ukuran=8):
        self.ukuran = ukuran
        self.bucket = [[] for _ in range(ukuran)]
        self._jumlah = 0

    def _indeks(self, kunci):
        """Ubah kunci jadi indeks bucket. O(1)."""
        return hash(kunci) % self.ukuran

    def __setitem__(self, kunci, nilai):
        """Simpan nilai. O(1) rata-rata."""
        if (self._jumlah + 1) / self.ukuran > 0.75:
            self._resize()
        idx = self._indeks(kunci)
        for pasangan in self.bucket[idx]:
            if pasangan[0] == kunci:
                pasangan[1] = nilai
                return
        self.bucket[idx].append([kunci, nilai])
        self._jumlah += 1

    def __getitem__(self, kunci):
        """Ambil nilai. O(1) rata-rata, O(n) jika satu bucket penuh."""
        idx = self._indeks(kunci)
        for k, v in self.bucket[idx]:
            if k == kunci:
                return v
        raise KeyError(kunci)

    def get(self, kunci, default=None):
        try:
            return self[kunci]
        except KeyError:
            return default

    def __delitem__(self, kunci):
        idx = self._indeks(kunci)
        for i, (k, _) in enumerate(self.bucket[idx]):
            if k == kunci:
                self.bucket[idx].pop(i)
                self._jumlah -= 1
                return
        raise KeyError(kunci)

    def __contains__(self, kunci):
        return self.get(kunci, _TIDAK_ADA) is not _TIDAK_ADA

    def __len__(self):
        return self._jumlah

    def _resize(self):
        """Perbesar tabel, lalu sebar ulang semua pasangan (rehash)."""
        lama = self.bucket
        self.ukuran *= 2
        self.bucket = [[] for _ in range(self.ukuran)]
        self._jumlah = 0
        for isi in lama:
            for k, v in isi:
                self[k] = v


_TIDAK_ADA = object()   # penanda supaya None tetap bisa jadi nilai

peta = HashMap(ukuran=4)
peta["Andi"] = 80
peta["Budi"] = 75
peta["Citra"] = 90
print("peta['Budi'] :", peta["Budi"])
print("peta['Andi'] :", peta["Andi"])
print("peta.get('Dedi'):", peta.get("Dedi"))
print("'Citra' in   :", "Citra" in peta)
print("len(peta)    :", len(peta))

peta["Budi"] = 78
print("setelah Budi = 78:", peta["Budi"])

del peta["Andi"]
print("hapus Andi, len:", len(peta), "| 'Andi' in:", "Andi" in peta)


# =========================================================
# 4. Collision: dua kunci masuk bucket yang sama
# =========================================================
judul("4. Collision (Tabrakan)")

# hash(10) == 10 dan hash(14) == 14. Pada ukuran 4, keduanya -> bucket 2.
kecil = HashMap(ukuran=4)
kecil[10] = "sepuluh"
kecil[14] = "empat belas"
kecil[18] = "delapan belas"

print("bucket[2]    :", kecil.bucket[2])
print("get(10)      :", kecil[10])
print("get(14)      :", kecil[14])
print("get(18)      :", kecil[18])


# =========================================================
# 5. Resize / rehash saat tabel makin penuh
# =========================================================
judul("5. Resize dan Rehash")

tumbuh = HashMap(ukuran=4)
print("ukuran awal  :", tumbuh.ukuran, "| batas muat 0.75 -> 3 item")

for i, nama in enumerate(["Andi", "Budi", "Citra", "Dedi", "Eka"]):
    tumbuh[nama] = i
    print(f"set {nama:5s} -> ukuran tabel: {tumbuh.ukuran}")

print("semua nilai  :", {n: tumbuh[n] for n in ["Andi", "Budi", "Citra", "Dedi", "Eka"]})


# =========================================================
# 6. Contoh nyata: hitung frekuensi kata
# =========================================================
judul("6. Contoh Nyata: Hitung Frekuensi Kata")

kalimat = "apel jeruk apel mangga jeruk apel"
hitungan = {}

for kata in kalimat.split():
    hitungan[kata] = hitungan.get(kata, 0) + 1

print("kalimat      :", kalimat)
print("frekuensi    :", hitungan)
print("paling sering:", max(hitungan, key=hitungan.get))   # apel -> 3


# =========================================================
# 7. Perbandingan: cari nilai di list vs dict (10.000 item)
# =========================================================
judul("7. Perbandingan Kecepatan (10.000 item)")

N = 10_000
daftar_kunci = [f"kunci-{i}" for i in range(N)]
daftar_nilai = list(range(N))
peta_nilai = dict(zip(daftar_kunci, daftar_nilai))

target = f"kunci-{N - 4000}"


def waktu(fungsi):
    """Jalankan fungsi sekali, kembalikan waktu dalam milidetik."""
    mulai = perf_counter()
    fungsi()
    return (perf_counter() - mulai) * 1000


def cari_list():
    return daftar_kunci.index(target)


print(f"list.index   : {waktu(cari_list):.3f} ms  (O(n), periksa satu-satu)")
print(f"dict[target] : {waktu(lambda: peta_nilai[target]):.3f} ms  (O(1) rata-rata)")
