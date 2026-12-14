# Learn Python

Catatan santai dan kumpulan kode buat belajar dasar-dasar Python dari nol. Isinya ringkas, cocok buat bahan contekan cepat atau latihan harian.

Urutan materi di repo ini mengikuti roadmap Python dari [roadmap.sh/python](https://roadmap.sh/python).

## 🗺️ Learning Roadmap (Visual Learning Path)

Diagram ini peta belajar repo. Baca dari atas ke bawah. Panah menunjukkan urutan belajar. Setiap tahap harus selesai sebelum lanjut.

```mermaid
graph TD
    A["🌱 MULAI<br/>Pasang Python<br/>python3 --version"]

    subgraph FONDASI["🌰 FONDASI — 00Basic (16 modul)"]
        B1["00 Pengantar"]
        B2["01–04 Dasar & Operator<br/>sintaks · variabel · @"]
        B3["05–07 String, Percabangan, Perulangan"]
        B4["08–11 Koleksi Data<br/>list → tuple → set → dict"]
        B5["12–16 Lanjutan<br/>casting · fungsi · exception · anotasi"]
        B6["🏗️ Project<br/>15 latihan"]
        B1 --> B2 --> B3 --> B4 --> B5 --> B6
    end

    subgraph STRUKTUR["🌿 STRUKTUR DATA — 01Data&Algoritm"]
        C1["00 Pengantar & Big O"]
        C2["01 Array & Linked List<br/>list · modul array · Node"]
        C3["Next · Modules<br/>built-in · custom"]
        C4["Next · Error Handling<br/>lanjutan"]
        C1 --> C2 --> C3 --> C4
    end

    A --> B1
    B6 --> C1

    classDef start fill:#1f6feb,stroke:#1f6feb,color:#ffffff
    classDef fondasi fill:#238636,stroke:#238636,color:#ffffff
    classDef struktur fill:#8957e5,stroke:#8957e5,color:#ffffff
    class A start
    class B1,B2,B3,B4,B5 fondasi
    class B6,C1,C2,C3,C4 struktur
```

### Cara baca diagram

| Warna | Arti |
| --- | --- |
| 🔵 Biru | Titik mulai |
| 🟢 Hijau | Fondasi — 16 modul Basic, urut dari 00 sampai 16 |
| 🟣 Ungu | Lanjutan — project, lalu struktur data |

| Tahap | Materi | Mulai di |
| --- | --- | --- |
| 1. Fondasi dasar | Pengantar, sintaks, variabel, operator, `@` | [INDEX Basic](./src/00Basic/00INDEX.md) |
| 2. Logika program | String, percabangan, perulangan | [INDEX Basic](./src/00Basic/00INDEX.md) |
| 3. Koleksi data | `list`, `tuple`, `set`, `dict` | [INDEX Basic](./src/00Basic/00INDEX.md) |
| 4. Fungsi dan kualitas kode | Casting, fungsi, exceptions, komentar, anotasi tipe | [INDEX Basic](./src/00Basic/00INDEX.md) |
| 5. Praktik | 15 project latihan | [Project](./src/00Basic/Project/LIST.md) |
| 6. Struktur data | Big O, array, linked list | [INDEX Data & Algorithm](./src/01Data&Algoritm/00INDEX.md) |
| 7. Lanjutan | Modules, Error Handling | [INDEX Data & Algorithm](./src/01Data&Algoritm/00INDEX.md) |

Jangan lompat tahap. Tahap berikutnya akan sulit jika tahap di atasnya belum dikuasai.

## Daftar Materi

* **[Basic](./src/00Basic)**
  * [INDEX](./src/00Basic/00INDEX.md) — Daftar isi Basic Python (16 modul dan saran project).
  * [INTRODUCTION](./src/00Basic/00INTRO.md) — Pengenalan Python.
  * [Basic Syntax](./src/00Basic/01syntax.md) — Dasar-dasar Python.
    * [CODE](./src/00Basic/01syntax.py) — Contoh kode Python.
  * [Variable](./src/00Basic/02variable.md) — Variabel dan penamaannya.
    * [CODE](./src/00Basic/02variable.py) — Contoh kode variabel.
  * [Operator](./src/00Basic/03operator.md) — Aritmetika, assignment, perbandingan, logika, identitas, keanggotaan, bitwise.
    * [CODE](./src/00Basic/03operator.py) — Contoh kode operator.
  * [Matrix Multiplication `@`](./src/00Basic/04_@.md) — Operator `@` untuk perkalian matriks.
    * [CODE](./src/00Basic/04_@.py) — Contoh kode operator `@`.
  * [Working with Strings](./src/00Basic/05strings.md) — Membuat, memotong, dan memanipulasi string.
    * [CODE](./src/00Basic/05strings.py) — Contoh kode string.
  * [Conditionals](./src/00Basic/06conditionals.md) — Percabangan `if`/`elif`/`else`, ternary, `match`/`case`.
    * [CODE](./src/00Basic/06conditionals.py) — Contoh kode percabangan.
  * [Loops](./src/00Basic/07loop.md) — Perulangan `for`/`while`, `range`, `break`/`continue`, nested loop.
    * [CODE](./src/00Basic/07loop.py) — Contoh kode perulangan.
  * [Lists](./src/00Basic/08list.md) — Daftar, indeks, slicing, metode list, dan penyalinan.
    * [CODE](./src/00Basic/08list.py) — Contoh kode list.
  * [Tuples](./src/00Basic/09tuples.md) — Tuple *immutable*, unpacking, dan kunci dictionary.
    * [CODE](./src/00Basic/09tuples.py) — Contoh kode tuple.
  * [Sets](./src/00Basic/10sets.md) — Koleksi unik, operasi himpunan, dan `frozenset`.
    * [CODE](./src/00Basic/10sets.py) — Contoh kode set.
  * [Dictionaries](./src/00Basic/11Dict.md) — Pasangan key-value, metode dict, dan dict bersarang.
    * [CODE](./src/00Basic/11Dict.py) — Contoh kode dictionary.
  * [Type Casting](./src/00Basic/12Typecasting.md) — Mengubah tipe data: `int`, `float`, `str`, `bool`, dan koleksi.
    * [CODE](./src/00Basic/12Typecasting.py) — Contoh kode type casting.
  * [Functions](./src/00Basic/13Functions.md) — `def`, parameter, `return`, `*args`, `**kwargs`, lambda, dan scope.
    * [CODE](./src/00Basic/13Functions.py) — Contoh kode fungsi.
  * [Exceptions](./src/00Basic/14exceptions.md) — `try`, `except`, `else`, `finally`, `raise`, dan exception sendiri.
    * [CODE](./src/00Basic/14exceptions.py) — Contoh kode penanganan error.
  * [Comments](./src/00Basic/15comments.md) — Komentar, docstring, `help()`, dan penanda TODO/FIXME.
    * [CODE](./src/00Basic/15comments.py) — Contoh kode komentar dan docstring.
  * [Type Annotations](./src/00Basic/16typeannotations.md) — Anotasi tipe: koleksi, `Optional`, `Union`, `Callable`, `TypedDict`.
    * [CODE](./src/00Basic/16typeannotations.py) — Contoh kode type hint.
  * **[Project](./src/00Basic/Project/LIST.md)** — Daftar 15 project latihan setelah 16 modul selesai.
* **[Data & Algorithm](./src/01Data&Algoritm)**
  * [INDEX](./src/01Data&Algoritm/00INDEX.md) — Daftar isi Data Structures and Algorithms.
  * [INTRODUCTION](./src/01Data&Algoritm/00INTRO.md) — Pengenalan struktur data, algoritma, dan Big O.
  * [Arrays and Linked Lists](./src/01Data&Algoritm/01Arrays_and_Linked-lists.md) — Array (`list`, modul `array`) dan linked list, plus Big O.
    * [CODE](./src/01Data&Algoritm/01Arrays_and_Linked-lists.py) — Contoh kode array dan linked list.
  * **Next**
    * [Modules INDEX](./src/01Data&Algoritm/Next/01Modules/INDEX.md) — Daftar isi modul.
      * [Built-in Modules](./src/01Data&Algoritm/Next/01Modules/built-in/built-in.md) — Modul bawaan Python.
      * [Custom Modules](./src/01Data&Algoritm/Next/01Modules/custom/custom.md) — Modul buatan sendiri.
    * [Error Handling](./src/01Data&Algoritm/Next/02ErrorHandling.md) — Penanganan error lanjutan.
      * [CODE](./src/01Data&Algoritm/Next/02ErrorHandling.py) — Contoh kode error handling.

## 🌐 Website

Situs TypeScript ada di folder [`web/`](./web). Stack: Vite 6, React 19, TypeScript 5, `marked` untuk render Markdown, `highlight.js` untuk pewarnaan kode Python, routing hash bawaan browser (tanpa react-router).

Situs membaca semua file `.md` dan `.py` dari folder `src` saat build melalui `import.meta.glob` di `web/src/content.ts`. File `.md` dan pasangan `.py` dengan nama sama digabung jadi satu halaman. Base path `./` membuat situs aman di subpath GitHub Pages (`/<repo>/`).

### Struktur folder `web/`

```text
web/
├── index.html          # Entry HTML
├── package.json        # Dependensi dan script
├── tsconfig.json       # Konfigurasi TypeScript
├── vite.config.ts      # Plugin React, base './', alias @src
├── src/
│   ├── main.tsx        # Render React ke #root
│   ├── App.tsx         # Sidebar, pencarian, halaman materi
│   ├── content.ts      # Baca src/**/*.md dan src/**/*.py saat build
│   ├── markdown.ts     # Render Markdown + highlight Python/bash
│   └── styles.css      # Gaya situs dan tema highlight.js
└── dist/               # Hasil build (dibuat oleh `npm run build`)
```

### Development lokal

Butuh Node.js 20 atau lebih baru.

```bash
cd web
npm install
npm run dev       # server pengembangan (Vite)
```

Perintah lain:

| Perintah | Fungsi |
| --- | --- |
| `npm run dev` | Jalankan server pengembangan |
| `npm run build` | Cek tipe (`tsc -b`) lalu build ke `web/dist/` |
| `npm run preview` | Lihat hasil build secara lokal |

### Deploy ke GitHub Pages

Aktifkan: **Settings → Pages → Build and deployment → Source: GitHub Actions**. Workflow di [`.github/workflows/pages.yml`](./.github/workflows/pages.yml) berjalan pada push ke `main`:

1. `actions/checkout@v4` dan `actions/setup-node@v4` (Node 20, cache npm).
2. `npm ci --prefix web` lalu `npm run build --prefix web`.
3. `actions/upload-pages-artifact@v3` untuk folder `web/dist`.
4. `actions/deploy-pages@v4` untuk menerbitkan situs.

### Tambah materi baru

Buat file `.md`, atau pasangan `.md` + `.py`, di `src`. Push ke `main`. Tidak perlu ubah kode website. Situs akan memuat file itu sendiri saat build berikutnya.

### Catatan

* `web/node_modules/` dan `web/dist/` tidak masuk git (lihat [`web/.gitignore`](./web/.gitignore)).
* Ada peringatan ukuran chunk JS di atas 500 kB saat build, tetapi build tetap lolos.
* Situs belum diterbitkan. Aktifkan GitHub Pages lalu push agar situs online.

1. **Pastikan Python udah ke-install:**
   ```bash
   python3 --version
   ```
2. **Clone repo ini:**
   ```bash
   git clone https://github.com/gh0st4n/Learn-Python
   cd Learn-Python
   ```
3. **Jalanin file kodenya:**
   ```bash
   python3 src/00Basic/nama_file.py
   ```

## 💻 Environment

* **OS:** [T4n OS](https://t4nos.t4nlabs.web.id) (Based on Void Linux)

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
