"""Testing.py — contoh kode untuk catatan src/14Testing/Testing.md

Mencakup: assert dasar, pola arrange-act-assert, unittest.TestCase, dan contoh test sederhana.

Jalankan:
    python3 "src/14Testing/Testing.py"
"""

import unittest


def hitung_diskon(harga, diskon_persen):
    return harga - (harga * diskon_persen // 100)


def bagi(a, b):
    if b == 0:
        raise ValueError("pembagi tidak boleh 0")
    return a / b


def main_assert():
    # Arrange-Act-Assert
    harga = 100
    diskon_persen = 10
    hasil = hitung_diskon(harga, diskon_persen)
    assert hasil == 90, f"harus 90, dapat {hasil}"
    print("test_hitung_diskon lulus")

    assert bagi(10, 2) == 5
    assert bagi(-4, 2) == -2
    try:
        bagi(1, 0)
    except ValueError as e:
        print("error tertangkap:", e)
    print("semua assert lulus")


class TestHitungDiskon(unittest.TestCase):
    def test_diskon_10_persen(self):
        self.assertEqual(hitung_diskon(100, 10), 90)

    def test_diskon_0_persen(self):
        self.assertEqual(hitung_diskon(100, 0), 100)

    def test_bagi_normal(self):
        self.assertEqual(bagi(10, 2), 5)

    def test_bagi_nol(self):
        with self.assertRaises(ValueError):
            bagi(1, 0)


def main():
    main_assert()
    print()
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestHitungDiskon)
    runner = unittest.TextTestRunner(verbosity=2)
    runner.run(suite)
    print("\nRingkasan: test selesai dijalankan.")


if __name__ == "__main__":
    main()
