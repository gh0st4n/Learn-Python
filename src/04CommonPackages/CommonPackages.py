"""CommonPackages.py — contoh kode untuk catatan src/04CommonPackages/CommonPackages.md

Mencakup: daftar package populer per kebutuhan dan cara memeriksa ketersediaannya.

Jalankan:
    python3 "src/04CommonPackages/CommonPackages.py"
"""

PAKET = {
    "Web dan HTTP": ["requests", "httpx", "flask", "fastapi", "django"],
    "Olah data dan angka": ["numpy", "pandas", "scipy", "matplotlib", "seaborn"],
    "Machine learning": ["sklearn", "tensorflow", "torch", "transformers"],
    "Scraping dan otomasi": ["bs4", "lxml", "selenium", "playwright"],
    "Pengujian dan kualitas": ["pytest", "ruff", "mypy", "coverage"],
    "Utilitas": ["click", "rich", "tqdm", "python-dotenv", "pydantic", "PIL"],
    "Database": ["sqlalchemy", "psycopg", "redis", "pymongo"],
}


def tersedia(nama):
    try:
        __import__(nama)
        return True
    except ImportError:
        return False


def main():
    print("Daftar package umum per kebutuhan")
    print("=" * 60)
    for kelompok, daftar in PAKET.items():
        print(f"\n{kelompok}:")
        for p in daftar:
            status = "terpasang" if tersedia(p) else "belum terpasang"
            print(f"  - {p:18s} : {status}")

    print("\nCatatan:")
    print("  * Package pihak ketiga perlu dipasang dulu: pip install <nama>.")
    print("  * Nama import bisa beda dengan nama di PyPI (mis. scikit-learn -> sklearn).")
    print("  * Untuk tugas ringan, pakai standard library dulu (json, csv, sqlite3).")


if __name__ == "__main__":
    main()
