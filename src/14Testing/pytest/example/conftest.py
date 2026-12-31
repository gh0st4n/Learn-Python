"""Fixture bersama untuk test di folder ini."""

import pytest


@pytest.fixture
def daftar_angka():
    """Data angka sederhana untuk test."""
    return [1, 2, 3, 4, 5]


@pytest.fixture(scope="module")
def konfigurasi():
    """Konfigurasi yang dibuat sekali per modul test."""
    return {"env": "test", "debug": False}
