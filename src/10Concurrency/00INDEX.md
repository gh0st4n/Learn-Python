# Daftar Isi — Concurrency

Urutan materi di folder ini mengikuti [roadmap.sh/python](https://roadmap.sh/python). Baca dari atas ke bawah.

## 00. Pengantar

* [Concurrency](./00INTRO.md) — Pengenalan concurrency, parallelism, GIL, dan pilihan pendekatan.

## 01. Asynchrony

* [Asynchrony](./Asynchrony.md) — Dasar `asyncio`: coroutine, `gather`, `TaskGroup`, timeout, Queue, async iterator, dan `to_thread`.
  * [CODE](./Asynchrony.py) — Contoh kode asyncio.

## 02. GIL

* [GIL](./GIL.md) — Global Interpreter Lock: dampak ke threading, I/O, Lock, dan free-threaded build.
  * [CODE](./GIL.py) — Contoh kode GIL: CPU-bound vs I/O-bound, Lock.

## 03. MultiProcessing

* [MultiProcessing](./MultiProcessing.md) — `Process`, `Pool`, `ProcessPoolExecutor`, `Queue`, `Pipe`, dan shared memory.
  * [CODE](./MultiProcessing.py) — Contoh kode multiprocessing.

## 04. Threading

* [Threading](./Threading.md) — `Thread`, `Lock`, `RLock`, `Semaphore`, `Event`, `Barrier`, `Queue`, dan `ThreadPoolExecutor`.
  * [CODE](./Threading.py) — Contoh kode threading.

## 05. Environments

* [Pipenv](./Environments/Pipenv.md) — Virtualenv dan dependensi dalam satu alur: `Pipfile`, `Pipfile.lock`, dev/prod, dan `.env`.
  * Contoh: [Environments/example/Pipenv/](./Environments/example/Pipenv/).
* [pyenv](./Environments/pyenv.md) — Manajemen beberapa versi Python: instalasi, `global`/`local`/`shell`, shim, dan `.python-version`.
  * Contoh: [Environments/example/pyenv/](./Environments/example/pyenv/).
* [virtualenv](./Environments/virtualenv.md) — Virtual environment tradisional: membuat, mengaktifkan, `requirements.txt`, dan perbandingan dengan `venv`.
  * Contoh: [Environments/example/virtualenv/](./Environments/example/virtualenv/).

## Cara Memakai Daftar Ini

1. Baca catatan dari awal sampai akhir.
2. Coba contoh kode kecil di Python atau notebook sebelum lanjut ke materi berikutnya.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
