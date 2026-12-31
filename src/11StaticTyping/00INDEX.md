# Daftar Isi — Static Typing

Urutan materi di folder ini mengikuti [roadmap.sh/python](https://roadmap.sh/python). Baca dari atas ke bawah.

## 00. Pengantar

* [INTRO](./00INTRO.md) — Pengenalan static typing: anotasi tipe, `Optional`/`Union`, `TypedDict`, `dataclass`, `mypy`/`pyright`/`pyre`, Pydantic, dan CI.

## 01. Mypy

* [mypy](./Modules/mypy.md) — Static type checker: instalasi, menjalankan, anotasi, `Optional`, `Protocol`, `Callable`, konfigurasi, `# type: ignore`, dan CI.
  * [CODE](./Modules/mypy.py) — Contoh kode anotasi tipe untuk mypy.

## 02. Pydantic

* [Pydantic](./Modules/Pydantic.md) — Validasi data saat runtime: `BaseModel`, `Field`, model bersarang, validator, `ValidationError`, `model_dump`, JSON, dan integrasi FastAPI.
  * [CODE](./Modules/Pydantic.py) — Contoh kode Pydantic dengan fallback validasi manual.

## 03. Pyre

* [Pyre](./Modules/pyre.md) — Static type checker dari Meta: instalasi, `pyre init`/`check`/`query`, mode `# pyre-strict`, anotasi tipe, `# pyre-ignore`, dan CI.
  * [CODE](./Modules/pyre.py) — Contoh kode anotasi tipe untuk pyre.

## 04. Pyright

* [Pyright](./Modules/pyright.md) — Static type checker dari Microsoft: instalasi, `pyrightconfig.json`, mode pemeriksaan, `Literal`, `# type: ignore`, stub, CI, dan `basedpyright`.
  * [CODE](./Modules/pyright.py) — Contoh kode anotasi tipe untuk pyright.

## 05. typing

* [typing](./Modules/typing.md) — Modul `typing`: `Any`, `Union`/`Optional`, `Callable`, `TypeVar`/`Generic`, `Protocol`, `TypedDict`, `Literal`, `Final`, `Annotated`, alias tipe, dan introspeksi.
  * [CODE](./Modules/typing.py) — Contoh kode modul `typing`.

## Cara Memakai Daftar Ini

1. Baca catatan dari awal sampai akhir.
2. Coba contoh kode kecil di Python atau notebook sebelum lanjut ke materi berikutnya.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
