"""Skrip pembantu untuk menjalankan tox di folder ini."""

import shutil
import subprocess
import sys

tox_bin = shutil.which("tox")

if tox_bin is None:
    print("tox belum terpasang.")
    print("Instal dengan: pip install tox")
    print("Lalu jalankan: tox")
    sys.exit(0)

print("Menjalankan tox...")
hasil = subprocess.run([tox_bin], cwd=__import__("os").path.dirname(__file__))
sys.exit(hasil.returncode)
