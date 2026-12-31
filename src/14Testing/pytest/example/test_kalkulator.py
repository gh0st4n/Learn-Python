"""Test untuk modul kalkulator."""

import pytest

from kalkulator import (
    bagi,
    hitung_diskon,
    kali,
    kurang,
    tambah,
)


def test_tambah_positif():
    assert tambah(2, 3) == 5


def test_tambah_negatif():
    assert tambah(-1, -2) == -3


def test_kurang():
    assert kurang(5, 2) == 3
    assert kurang(0, 3) == -3


def test_kali():
    assert kali(3, 4) == 12
    assert kali(0, 99) == 0


def test_bagi():
    assert bagi(10, 2) == 5.0


def test_bagi_nol():
    with pytest.raises(ValueError, match="pembagi tidak boleh 0"):
        bagi(1, 0)


@pytest.mark.parametrize("harga, persen, hasil", [
    (100, 10, 90),
    (50, 0, 50),
    (200, 50, 100),
    (100, 100, 0),
])
def test_hitung_diskon(harga, persen, hasil):
    assert hitung_diskon(harga, persen) == hasil


@pytest.mark.parametrize("persen", [-1, 101])
def test_hitung_diskon_error(persen):
    with pytest.raises(ValueError):
        hitung_diskon(100, persen)


def test_jumlah_daftar(daftar_angka):
    assert sum(daftar_angka) == 15


def test_panjang_daftar(daftar_angka):
    assert len(daftar_angka) == 5


def test_konfigurasi(konfigurasi):
    assert konfigurasi["env"] == "test"
    assert konfigurasi["debug"] is False


@pytest.mark.skip(reason="contoh skip")
def test_skip():
    assert False


@pytest.mark.xfail(reason="contoh xfail")
def test_xfail():
    assert 1 == 2
