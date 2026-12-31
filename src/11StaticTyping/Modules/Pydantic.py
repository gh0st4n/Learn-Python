"""
Pydantic.py — contoh kode untuk catatan src/11StaticTyping/Modules/Pydantic.md

Mencakup: BaseModel, tipe otomatis, default, Field, model bersarang,
field_validator, model_validator, ValidationError, model_dump, dan JSON.

Catatan:
- Pydantic adalah package pihak ketiga: pip install pydantic
- Jika Pydantic belum terpasang, skrip tetap jalan dan menampilkan konsep
  dengan validasi manual sederhana.
- Folder ini berisi typing.py (materi) yang menutupi modul bawaan `typing`.
  Folder skrip dihapus dari sys.path agar impor tetap benar.

Jalankan:
    python3 "src/11StaticTyping/Modules/Pydantic.py"
"""

import os
import sys

_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path = [p for p in sys.path if os.path.abspath(p or os.getcwd()) != _DIR]

try:
    from pydantic import BaseModel, Field, ValidationError, field_validator, model_validator
    PYDANTIC_ADA = True
except ImportError:
    PYDANTIC_ADA = False


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 50)
    print(teks)
    print("=" * 50)


def validasi_manual_user(data):
    """Tiruan sederhana validasi Pydantic saat Pydantic belum terpasang."""
    if not isinstance(data.get("nama"), str):
        raise ValueError("nama harus str")
    umur = data.get("umur")
    if isinstance(umur, str) and umur.isdigit():
        umur = int(umur)
    if not isinstance(umur, int):
        raise ValueError("umur harus int")
    return {"nama": data["nama"], "umur": umur}


def main():
    # -----------------------------------------------------
    # 0. Info Pydantic
    # -----------------------------------------------------
    judul("0. Info Pydantic")
    print("Pydantic terpasang:", PYDANTIC_ADA)
    if PYDANTIC_ADA:
        print("versi             :", __import__("pydantic").__version__)
    else:
        print("Pasang dengan     : pip install pydantic")
    print("Pydantic memvalidasi data saat runtime memakai anotasi tipe.")

    # -----------------------------------------------------
    # 1. BaseModel dasar
    # -----------------------------------------------------
    judul("1. BaseModel Dasar")
    if PYDANTIC_ADA:
        class User(BaseModel):
            nama: str
            umur: int

        u = User(nama="Andi", umur="25")
        print("objek    :", u)
        print("tipe umur:", type(u.umur).__name__)
        print("konversi : '25' (str) diubah otomatis jadi 25 (int)")
    else:
        try:
            u = validasi_manual_user({"nama": "Andi", "umur": "25"})
            print("hasil validasi manual:", u)
        except ValueError as e:
            print("error:", e)
        print("Dengan Pydantic: class User(BaseModel) otomatis mengubah '25' jadi 25.")

    # -----------------------------------------------------
    # 2. Default dan opsional
    # -----------------------------------------------------
    judul("2. Default dan Opsional")
    if PYDANTIC_ADA:
        class Item(BaseModel):
            nama: str
            jumlah: int = 1
            catatan: str | None = None

        i = Item(nama="Buku")
        print("item     :", i)
        print("default jumlah:", i.jumlah)
        print("default catatan:", i.catatan)
    else:
        item = {"nama": "Buku", "jumlah": 1, "catatan": None}
        print("tanpa Pydantic:", item)
        print("Dengan Pydantic: jumlah=1 dan catatan=None terisi otomatis.")

    # -----------------------------------------------------
    # 3. Field: batasan nilai
    # -----------------------------------------------------
    judul("3. Field: Batasan Nilai")
    if PYDANTIC_ADA:
        class Produk(BaseModel):
            nama: str = Field(min_length=2, max_length=50)
            harga: float = Field(gt=0, description="Harga dalam rupiah")
            stok: int = Field(ge=0, default=0)

        p = Produk(nama="Pensil", harga=3000)
        print("produk   :", p)

        try:
            Produk(nama="X", harga=-5)
        except ValidationError as e:
            print("error    :", e.error_count(), "masalah terdeteksi")
            for err in e.errors():
                print(" -", err["loc"], "->", err["msg"])
    else:
        for nama, harga in [("Pensil", 3000), ("X", -5)]:
            ok = len(nama) >= 2 and harga > 0
            print(f"produk {nama!r}, harga {harga}: {'valid' if ok else 'tidak valid'}")
        print("Dengan Pydantic: Field(min_length=2) dan Field(gt=0) memeriksa ini.")

    # -----------------------------------------------------
    # 4. Model bersarang
    # -----------------------------------------------------
    judul("4. Model Bersarang")
    if PYDANTIC_ADA:
        class Alamat(BaseModel):
            kota: str
            kode_pos: str

        class Pelanggan(BaseModel):
            nama: str
            alamat: Alamat

        c = Pelanggan(nama="Andi", alamat={"kota": "Bandung", "kode_pos": "40111"})
        print("pelanggan:", c)
        print("kota     :", c.alamat.kota)
        print("dict bersarang otomatis diubah jadi objek Alamat.")
    else:
        data = {"nama": "Andi", "alamat": {"kota": "Bandung", "kode_pos": "40111"}}
        print("tanpa Pydantic:", data)
        print("Dengan Pydantic: dict alamat diubah otomatis menjadi objek Alamat.")

    # -----------------------------------------------------
    # 5. field_validator dan model_validator
    # -----------------------------------------------------
    judul("5. Validator")
    if PYDANTIC_ADA:
        class Akun(BaseModel):
            email: str
            kata_sandi: str

            @field_validator("email")
            @classmethod
            def email_harus_at(cls, v):
                if "@" not in v:
                    raise ValueError("email harus mengandung @")
                return v.lower()

            @model_validator(mode="after")
            def sandi_minimal(self):
                if len(self.kata_sandi) < 6:
                    raise ValueError("kata sandi minimal 6 karakter")
                return self

        a = Akun(email="Andi@Contoh.com", kata_sandi="rahasia123")
        print("akun valid:", a)
        print("email dinormalisasi:", a.email)

        try:
            Akun(email="andi-contoh.com", kata_sandi="123")
        except ValidationError as e:
            print("error    :", e.error_count(), "masalah")
            for err in e.errors():
                print(" -", err["loc"], "->", err["msg"])
    else:
        email = "Andi@Contoh.com"
        print("email dinormalisasi:", email.lower())
        try:
            raise ValueError("email harus mengandung @")
        except ValueError as e:
            print("error    :", e)
        print("Dengan Pydantic: dekorator @field_validator dan @model_validator.")

    # -----------------------------------------------------
    # 6. ValidationError saat data salah
    # -----------------------------------------------------
    judul("6. Data Salah Menjadi ValidationError")
    if PYDANTIC_ADA:
        class User2(BaseModel):
            nama: str
            umur: int

        try:
            User2(nama="Andi", umur="bukan angka")
        except ValidationError as e:
            print("error    :", e.error_count(), "masalah")
            for err in e.errors():
                print(" -", err["loc"], "->", err["msg"])
    else:
        try:
            validasi_manual_user({"nama": "Andi", "umur": "bukan angka"})
        except ValueError as e:
            print("error manual:", e)
        print("Dengan Pydantic: ValidationError dengan daftar error terstruktur.")

    # -----------------------------------------------------
    # 7. model_dump dan JSON
    # -----------------------------------------------------
    judul("7. model_dump dan JSON")
    if PYDANTIC_ADA:
        class User3(BaseModel):
            nama: str
            umur: int
            aktif: bool = True

        u = User3(nama="Andi", umur=25)
        print("model_dump      :", u.model_dump())
        print("model_dump_json :", u.model_dump_json())

        u2 = User3.model_validate({"nama": "Budi", "umur": 30})
        print("model_validate  :", u2)

        u3 = User3.model_validate_json('{"nama": "Citra", "umur": 22}')
        print("dari JSON       :", u3)
    else:
        import json
        data = {"nama": "Andi", "umur": 25, "aktif": True}
        print("dict ke JSON:", json.dumps(data))
        print("JSON ke dict:", json.loads('{"nama": "Citra", "umur": 22}'))
        print("Dengan Pydantic: model_dump(), model_dump_json(), model_validate(), model_validate_json().")

    # -----------------------------------------------------
    # 8. Ringkasan
    # -----------------------------------------------------
    judul("8. Ringkasan")
    print("BaseModel         -> class data dengan anotasi tipe")
    print("Konversi tipe     -> '25' jadi 25 jika cocok")
    print("Field             -> batasan (min_length, gt, ge, default)")
    print("Model bersarang   -> validasi struktur bertingkat")
    print("Validator         -> aturan khusus (@field_validator, @model_validator)")
    print("ValidationError   -> daftar error terstruktur")
    print("model_dump/json   -> konversi ke dict/JSON")
    print("Pydantic + FastAPI-> validasi request/response otomatis")


if __name__ == "__main__":
    main()
