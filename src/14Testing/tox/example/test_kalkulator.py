"""Test untuk modul kalkulator."""

from kalkulator import bagi, tambah


def test_tambah():
    assert tambah(2, 3) == 5
    assert tambah(-1, 1) == 0


def test_bagi():
    assert bagi(10, 2) == 5.0


def test_bagi_nol():
    import pytest

    with pytest.raises(ValueError):
        bagi(1, 0)
