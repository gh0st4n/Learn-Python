"""Modul kalkulator sederhana untuk contoh unittest."""


def tambah(a, b):
    return a + b


def kurang(a, b):
    return a - b


def kali(a, b):
    return a * b


def bagi(a, b):
    if b == 0:
        raise ValueError("pembagi tidak boleh 0")
    return a / b


def hitung_diskon(harga, persen):
    if persen < 0 or persen > 100:
        raise ValueError("persen harus 0..100")
    return harga - (harga * persen // 100)
