# Daftar Isi — Code Formatting

Urutan materi di folder ini mengikuti [roadmap.sh/python](https://roadmap.sh/python). Baca dari atas ke bawah.

## 00. Pengantar

* [INTRO](./00INTRO.md) — Pengenalan code formatting: PEP 8, formatter vs linter, Black/Ruff/YAPF, `pyproject.toml`, pre-commit, dan CI.

## 01. Black

* [Black](./black.md) — Formatter otomatis: instalasi, perintah dasar, aturan gaya, `# fmt: off`, konfigurasi `pyproject.toml`, editor, pre-commit, dan CI.
  * Contoh: [example/black/](./example/black/).

## 02. Ruff

* [Ruff](./ruff.md) — Linter dan formatter cepat: `ruff check`, `ruff format`, kode aturan, konfigurasi `pyproject.toml`, `# noqa`, editor, pre-commit, dan CI.
  * Contoh: [example/ruff/](./example/ruff/).

## 03. YAPF

* [YAPF](./yapf.md) — Formatter dengan banyak opsi gaya: `yapf -i`, pilihan `--style`, konfigurasi `[tool.yapf]`, `# yapf: disable`, editor, pre-commit, dan CI.
  * Contoh: [example/yapf/](./example/yapf/).

## 04. Documentation

* [Sphinx](./Documentation/Sphinx.md) — Dokumentasi dengan Sphinx: `sphinx-quickstart`, `conf.py`, reStructuredText, `autodoc`, `napoleon`, tema, MyST, Read the Docs, dan CI.
  * Contoh: [Documentation/example/](./Documentation/example/).

## Cara Memakai Daftar Ini

1. Baca catatan dari awal sampai akhir.
2. Coba contoh kode kecil di Python atau notebook sebelum lanjut ke materi berikutnya.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
