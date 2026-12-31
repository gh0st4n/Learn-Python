"""Test untuk modul kalkulator menggunakan unittest."""

import unittest

from kalkulator import bagi, hitung_diskon, kali, kurang, tambah


class TestTambah(unittest.TestCase):
    def test_positif(self):
        self.assertEqual(tambah(2, 3), 5)

    def test_negatif(self):
        self.assertEqual(tambah(-1, -2), -3)

    def test_nol(self):
        self.assertEqual(tambah(0, 0), 0)


class TestKurang(unittest.TestCase):
    def test_dasar(self):
        self.assertEqual(kurang(5, 2), 3)
        self.assertEqual(kurang(0, 3), -3)


class TestKali(unittest.TestCase):
    def test_dasar(self):
        self.assertEqual(kali(3, 4), 12)
        self.assertEqual(kali(0, 99), 0)


class TestBagi(unittest.TestCase):
    def test_dasar(self):
        self.assertEqual(bagi(10, 2), 5.0)

    def test_nol(self):
        with self.assertRaises(ValueError):
            bagi(1, 0)


class TestHitungDiskon(unittest.TestCase):
    def test_berbagai(self):
        kasus = [(100, 10, 90), (50, 0, 50), (200, 50, 100), (100, 100, 0)]
        for harga, persen, hasil in kasus:
            with self.subTest(harga=harga, persen=persen):
                self.assertEqual(hitung_diskon(harga, persen), hasil)

    def test_error(self):
        with self.assertRaises(ValueError):
            hitung_diskon(100, -1)
        with self.assertRaises(ValueError):
            hitung_diskon(100, 101)


class TestSetUpTearDown(unittest.TestCase):
    def setUp(self):
        self.angka = [1, 2, 3, 4, 5]

    def tearDown(self):
        self.angka = None

    def test_jumlah(self):
        self.assertEqual(sum(self.angka), 15)

    def test_panjang(self):
        self.assertEqual(len(self.angka), 5)


if __name__ == "__main__":
    unittest.main(argv=[""], exit=False, verbosity=0)
