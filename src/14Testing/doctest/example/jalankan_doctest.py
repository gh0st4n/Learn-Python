"""Skrip untuk menjalankan doctest dari modul kalkulator dan file teks."""

import doctest
import os
import sys

# Tambahkan folder ini ke path agar kalkulator bisa diimpor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import kalkulator

print("=== Uji modul kalkulator ===")
hasil_modul = doctest.testmod(kalkulator, verbose=False)
print(hasil_modul)

print("\n=== Uji file contoh.txt ===")
path_txt = os.path.join(os.path.dirname(os.path.abspath(__file__)), "contoh.txt")
hasil_file = doctest.testfile(path_txt, module_relative=False, verbose=False)
print(hasil_file)
