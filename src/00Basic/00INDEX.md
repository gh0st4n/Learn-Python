# Daftar Isi — Basic Python

Urutan materi di folder ini mengikuti [roadmap.sh/python](https://roadmap.sh/python). Baca dari atas ke bawah.

## 00. Pengantar

* [INTRODUCTION](./00INTRO.md) — Pengenalan Python.

## 01–04. Dasar dan Operator

* [01 Basic Syntax](./01syntax.md) — Dasar-dasar Python.
  * [CODE](./01syntax.py) — Contoh kode Python.
* [02 Variable](./02variable.md) — Variabel dan penamaannya.
  * [CODE](./02variable.py) — Contoh kode variabel.
* [03 Operator](./03operator.md) — Aritmetika, assignment, perbandingan, logika, identitas, keanggotaan, bitwise.
  * [CODE](./03operator.py) — Contoh kode operator.
* [04 Matrix Multiplication `@`](./04_@.md) — Operator `@` untuk perkalian matriks.
  * [CODE](./04_@.py) — Contoh kode operator `@`.

## 05–07. String, Percabangan, dan Perulangan

* [05 Working with Strings](./05strings.md) — Membuat, memotong, dan memanipulasi string.
  * [CODE](./05strings.py) — Contoh kode string.
* [06 Conditionals](./06conditionals.md) — Percabangan `if`/`elif`/`else`, ternary, `match`/`case`.
  * [CODE](./06conditionals.py) — Contoh kode percabangan.
* [07 Loops](./07loop.md) — Perulangan `for`/`while`, `range`, `break`/`continue`, nested loop.
  * [CODE](./07loop.py) — Contoh kode perulangan.

## 08–11. Koleksi Data

* [08 Lists](./08list.md) — Daftar, indeks, slicing, metode list, dan penyalinan.
  * [CODE](./08list.py) — Contoh kode list.
* [09 Tuples](./09tuples.md) — Tuple *immutable*, unpacking, dan kunci dictionary.
  * [CODE](./09tuples.py) — Contoh kode tuple.
* [10 Sets](./10sets.md) — Koleksi unik, operasi himpunan, dan `frozenset`.
  * [CODE](./10sets.py) — Contoh kode set.
* [11 Dictionaries](./11Dict.md) — Pasangan key-value, metode dict, dan dict bersarang.
  * [CODE](./11Dict.py) — Contoh kode dictionary.

## 12–16. Konversi, Fungsi, dan Kualitas Kode

* [12 Type Casting](./12Typecasting.md) — Mengubah tipe data: `int`, `float`, `str`, `bool`, dan koleksi.
  * [CODE](./12Typecasting.py) — Contoh kode type casting.
* [13 Functions](./13Functions.md) — `def`, parameter, `return`, `*args`, `**kwargs`, lambda, dan scope.
  * [CODE](./13Functions.py) — Contoh kode fungsi.
* [14 Exceptions](./14exceptions.md) — `try`, `except`, `else`, `finally`, `raise`, dan exception sendiri.
  * [CODE](./14exceptions.py) — Contoh kode penanganan error.
* [15 Comments](./15comments.md) — Komentar, docstring, `help()`, dan penanda TODO/FIXME.
  * [CODE](./15comments.py) — Contoh kode komentar dan docstring.
* [16 Type Annotations](./16typeannotations.md) — Anotasi tipe: koleksi, `Optional`, `Union`, `Callable`, `TypedDict`.
  * [CODE](./16typeannotations.py) — Contoh kode type hint.

## Setelah 16 Modul: Saran Project

Kalau semua modul selesai, kerjakan project latihan di folder [Project](./Project/LIST.md).

* [Daftar Project](./Project/LIST.md) — 15 project dari mudah ke sulit: CLI, kuis, inventaris, dan lainnya, lengkap dengan rubrik dan checklist.

## Cara Memakai Daftar Ini

1. Baca catatan `NNnama.md` dari awal sampai akhir.
2. Buka `NNnama.py`, lalu jalankan file itu.

   ```bash
   python3 src/00Basic/nama_file.py
   ```

3. Salin contoh kode ke file baru. Coba ubah nilai dan lihat hasilnya.
4. Ulangi untuk modul berikutnya.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
