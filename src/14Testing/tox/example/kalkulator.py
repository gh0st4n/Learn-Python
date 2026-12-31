"""Modul kalkulator sederhana untuk contoh tox + pytest."""


def tambah(a, b):
    return a + b


def bagi(a, b):
    if b == 0:
        raise ValueError("pembagi tidak boleh 0")
    return a / b
