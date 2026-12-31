"""Modul kalkulator dengan doctest.

Contoh penggunaan modul:

>>> tambah(2, 3)
5
>>> kurang(5, 2)
3
>>> kali(3, 4)
12
>>> bagi(10, 2)
5.0
>>> bagi(1, 0)
Traceback (most recent call last):
    ...
ZeroDivisionError: division by zero
"""


def tambah(a, b):
    """Menjumlahkan dua angka.

    >>> tambah(2, 3)
    5
    >>> tambah(-1, 1)
    0
    >>> tambah(0, 0)
    0
    """
    return a + b


def kurang(a, b):
    """Mengurangkan b dari a.

    >>> kurang(5, 2)
    3
    >>> kurang(0, 3)
    -3
    """
    return a - b


def kali(a, b):
    """Mengalikan dua angka.

    >>> kali(3, 4)
    12
    >>> kali(0, 99)
    0
    """
    return a * b


def bagi(a, b):
    """Membagi a dengan b.

    >>> bagi(10, 2)
    5.0
    >>> bagi(1, 0)
    Traceback (most recent call last):
        ...
    ZeroDivisionError: division by zero
    """
    return a / b


def akar_kuadrat(x):
    """Menghitung akar kuadrat dengan pembulatan 2 desimal.

    >>> akar_kuadrat(9)  # doctest: +ELLIPSIS
    3.0...
    >>> akar_kuadrat(2)  # doctest: +ELLIPSIS
    1.41...
    """
    import math
    return round(math.sqrt(x), 2)


if __name__ == "__main__":
    import doctest
    doctest.testmod(verbose=True)
