"""Skrip pembantu untuk menjalankan pytest di folder ini."""

import shutil
import subprocess
import sys

pytest_bin = shutil.which("pytest")

if pytest_bin is None:
    print("pytest belum terpasang.")
    print("Instal dengan: pip install pytest")
    print("Lalu jalankan: pytest")
    sys.exit(0)

print("Menjalankan pytest...")
hasil = subprocess.run([pytest_bin, "-q"], cwd=__import__("os").path.dirname(__file__))
sys.exit(hasil.returncode)
