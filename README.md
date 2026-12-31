# Learn Python

Catatan santai dan kumpulan kode buat belajar dasar-dasar Python dari nol. Isinya ringkas, cocok buat bahan contekan cepat atau latihan harian.

Urutan materi di repo ini mengikuti roadmap Python dari [roadmap.sh/python](https://roadmap.sh/python).

## 🗺️ Learning Roadmap (Visual Learning Path)

Diagram ini peta belajar repo. Baca dari atas ke bawah. Panah menunjukkan urutan belajar. Setiap tahap harus selesai sebelum lanjut.

```mermaid
graph TD
    A["🌱 MULAI<br/>Pasang Python<br/>python3 --version"]

    subgraph S00["🌰 00Basic — Basic Python (16 modul + Project)"]
        B1["00 Pengantar"]
        B2["01–04 Dasar & Operator"]
        B3["05–07 String, Percabangan, Perulangan"]
        B4["08–11 Koleksi Data"]
        B5["12–16 Lanjutan"]
        B6["Project · 15 latihan"]
        B1 --> B2 --> B3 --> B4 --> B5 --> B6
    end

    subgraph S01["🌿 01Data&Algorithm — Struktur Data & Algoritma"]
        C1["00 Pengantar & Big O"]
        C2["01–05 Struktur data & sorting"]
        C3["Next · Modules & Error Handling"]
        C4["Next · Lambda, Decorator, Iterator, Regex, Scope"]
        C1 --> C2 --> C3 --> C4
    end

    subgraph S02["02OOP — Object Oriented Programming"]
        D1["OOP · Class · Method · Encapsulation · Inheritance"]
    end

    subgraph S03["03PackageManagers — Package Manager"]
        E1["PyPI · pip · Conda · uv · Poetry · PDM"]
    end

    subgraph S04["04CommonPackages — Common Packages"]
        F1["Package populer & pyproject.toml"]
    end

    subgraph S05["05ListComprehensions"]
        G1["List / dict / set comprehension"]
    end

    subgraph S06["06GeneratorExpressions"]
        H1["Generator expression & lazy"]
    end

    subgraph S07["07Paradigms"]
        I1["Prosedural · Fungsional · OOP"]
    end

    subgraph S08["08ContextManager"]
        J1["with · __enter__/__exit__ · @contextmanager"]
    end

    subgraph S09["09Learn-a-Framework"]
        K1["Dash · Pyramid · aiohttp · Sanic · Tornado · gevent · Django · FastAPI · Flask"]
    end

    subgraph S10["10Concurrency"]
        L1["Asyncio · GIL · Multiprocessing · Threading"]
        L2["Environments · Pipenv · pyenv · virtualenv"]
        L1 --> L2
    end

    subgraph S11["11StaticTyping"]
        M1["mypy · Pyright · Pyre · typing · Pydantic"]
    end

    subgraph S12["12CodeFormatting"]
        N1["Black · Ruff · YAPF · Sphinx"]
    end

    subgraph S13["13FileHandling"]
        O1["open · JSON · CSV · pathlib · glob"]
    end

    subgraph S14["14Testing"]
        P1["unittest · pytest · doctest · tox"]
    end

    A --> B1
    B6 --> C1
    C4 --> D1
    D1 --> E1
    E1 --> F1
    F1 --> G1
    G1 --> H1
    H1 --> I1
    I1 --> J1
    J1 --> K1
    K1 --> L1
    L2 --> M1
    M1 --> N1
    N1 --> O1
    O1 --> P1

    classDef start fill:#1f6feb,stroke:#1f6feb,color:#ffffff
    class A start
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
| 6. Struktur data | Big O, array, linked list | [INDEX Data & Algorithm](./src/01Data&Algorithm/00INDEX.md) |
| 7. Lanjutan | Modules, Error Handling | [INDEX Data & Algorithm](./src/01Data&Algorithm/00INDEX.md) |
| 8. Object Oriented Programming | Class, method, encapsulation, inheritance | [INDEX OOP](./src/02OOP/00INDEX.md) |
| 9. Package Manager | PyPI, pip, venv, dan alat lain | [INDEX Package Managers](./src/03PackageManagers/00INDEX.md) |
| 10. Common Packages | Paket populer dan `pyproject.toml` | [INDEX Common Packages](./src/04CommonPackages/00INDEX.md) |
| 11. List Comprehensions | List comprehension, filter, nested loop | [INDEX List Comprehensions](./src/05ListComprehensions/00INDEX.md) |
| 12. Generator Expressions | Generator expression, lazy, hemat memori | [INDEX Generator Expressions](./src/06GeneratorExpressions/00INDEX.md) |
| 13. Paradigms | Prosedural, fungsional, OOP | [INDEX Paradigms](./src/07Paradigms/00INDEX.md) |
| 14. Context Manager | `with`, `__enter__`/`__exit__`, `@contextmanager` | [INDEX Context Manager](./src/08ContextManager/00INDEX.md) |
| 15. Learn a Framework | Framework web, Django, Flask, FastAPI | [INDEX Learn a Framework](./src/09Learn-a-Framework/00INDEX.md) |
| 16. Concurrency | Threading, multiprocessing, GIL, asyncio | [INDEX Concurrency](./src/10Concurrency/00INDEX.md) |
| 17. Static Typing | Anotasi tipe, `mypy`, `pyright`, Pydantic | [INDEX Static Typing](./src/11StaticTyping/00INDEX.md) |
| 18. Code Formatting | PEP 8, Black, Ruff, YAPF, pre-commit | [INDEX Code Formatting](./src/12CodeFormatting/00INDEX.md) |
| 19. File Handling | `open`, mode file, JSON, CSV, `pathlib` | [INDEX File Handling](./src/13FileHandling/00INDEX.md) |
| 20. Testing | Jenis test, `unittest`, `pytest`, `doctest`, `tox` | [INDEX Testing](./src/14Testing/00INDEX.md) |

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
* **[Data & Algorithm](./src/01Data&Algorithm)**
  * [INDEX](./src/01Data&Algorithm/00INDEX.md) — Daftar isi Data Structures and Algorithms.
  * [INTRODUCTION](./src/01Data&Algorithm/00INTRO.md) — Pengenalan struktur data, algoritma, dan Big O.
  * [Arrays and Linked Lists](./src/01Data&Algorithm/01Arrays_and_Linked-lists.md) — Array (`list`, modul `array`) dan linked list, plus Big O.
    * [CODE](./src/01Data&Algorithm/01Arrays_and_Linked-lists.py) — Contoh kode array dan linked list.
  * [Hash Maps](./src/01Data&Algorithm/02HashMaps.md) — HashMap (`dict`), fungsi hash, collision, dan resize.
    * [CODE](./src/01Data&Algorithm/02HashMaps.py) — Contoh kode HashMap, termasuk HashMap buatan sendiri.
  * [Binary Search Tree](./src/01Data&Algorithm/03Binary-Search-Tree.md) — BST, insert/search, traversal, delete, dan pohon tidak seimbang.
    * [CODE](./src/01Data&Algorithm/03Binary-Search-Tree.py) — Contoh kode Binary Search Tree.
  * [Recursion](./src/01Data&Algorithm/04Recursion.md) — Rekursi, base case, call stack, memoization, dan batas rekursi.
    * [CODE](./src/01Data&Algorithm/04Recursion.py) — Contoh kode rekursi.
  * [Sorting Algoritms](./src/01Data&Algorithm/05SortingAlgorithm.md) — Bubble, selection, insertion, merge, quick sort, dan `sorted()`.
    * [CODE](./src/01Data&Algorithm/05SortingAlgorithm.py) — Contoh kode sorting.
  * **Next**
    * [Modules INDEX](./src/01Data&Algorithm/Next/01Modules/00INDEX.md) — Daftar isi modul.
      * [01 Modules](./src/01Data&Algorithm/Next/01Modules/01Modules.md) — Modul, cara import, modul bawaan, package, dan modul buatan sendiri.
        * [CODE](./src/01Data&Algorithm/Next/01Modules/01Modules.py) — Contoh kode modul.
      * [Built-in Modules](./src/01Data&Algorithm/Next/01Modules/built-in/built-in.md) — Modul bawaan Python: `collections`, `itertools`, `re`, dan lainnya.
        * [CODE](./src/01Data&Algorithm/Next/01Modules/built-in/built-in.py) — Contoh kode modul bawaan.
      * [Custom Modules](./src/01Data&Algorithm/Next/01Modules/custom/custom.md) — Modul buatan sendiri, package, dan `__init__.py`.
        * [CODE](./src/01Data&Algorithm/Next/01Modules/custom/custom.py) — Contoh kode modul buatan sendiri.
    * [Error Handling](./src/01Data&Algorithm/Next/02ErrorHandling.md) — Exception, `raise`, exception sendiri, context manager, retry, dan logging.
      * [CODE](./src/01Data&Algorithm/Next/02ErrorHandling.py) — Contoh kode error handling.
    * [Lambdas](./src/01Data&Algorithm/Next/03Lambdas.md) — Fungsi anonim, `key`, `map`/`filter`/`reduce`, closure, dan late binding.
      * [CODE](./src/01Data&Algorithm/Next/03Lambdas.py) — Contoh kode lambda.
    * [Decorators](./src/01Data&Algorithm/Next/04Decorators.md) — Fungsi sebagai objek, sintaks `@`, `wraps`, decorator berargumen, dan stacking.
      * [CODE](./src/01Data&Algorithm/Next/04Decorators.py) — Contoh kode decorator.
    * [Iterators](./src/01Data&Algorithm/Next/05Iterators.md) — `iter()`/`next()`, iterator buatan sendiri, generator, dan iterator lazy.
      * [CODE](./src/01Data&Algorithm/Next/05Iterators.py) — Contoh kode iterator.
    * [Regular Expressions](./src/01Data&Algorithm/Next/06RegularExpressions.md) — Pola regex, grup, flag, greedy vs lazy, dan validasi.
      * [CODE](./src/01Data&Algorithm/Next/06RegularExpressions.py) — Contoh kode regex.
    * [Variable Scope](./src/01Data&Algorithm/Next/07VariableScope.md) — Scope lokal/global, LEGB, `global`, `nonlocal`, dan closure.
      * [CODE](./src/01Data&Algorithm/Next/07VariableScope.py) — Contoh kode variable scope.
* **[Object Oriented Programming](./src/02OOP)**
  * [INDEX](./src/02OOP/00INDEX.md) — Daftar isi Object Oriented Programming.
  * [OOP](./src/02OOP/OOP.md) — Pengenalan OOP, class, object, pilar OOP, dan dunder method.
    * [CODE](./src/02OOP/OOP.py) — Contoh kode gabungan Classes, Encapsulation, Inheritance, dan Methods.
  * [Classes](./src/02OOP/Classes/Classes.md) — Class, object, `__init__`, atribut, `__str__`, dan `dataclass`.
    * [CODE](./src/02OOP/Classes/Classes.py) — Contoh kode class.
  * [Methods](./src/02OOP/Methods/Methods.md) — Instance method, classmethod, staticmethod, chaining, dan overloading.
    * [CODE](./src/02OOP/Methods/Methods.py) — Contoh kode method.
  * [Encapsulation](./src/02OOP/Encapsulation/Encapsulation.md) — Atribut `_` dan `__`, property, setter, dan validasi.
    * [CODE](./src/02OOP/Encapsulation/Encapsulation.py) — Contoh kode encapsulation.
  * [Inheritance](./src/02OOP/Inheritance/Inheritance.md) — Pewarisan, override, `super()`, MRO, class abstrak, dan composition.
    * [CODE](./src/02OOP/Inheritance/Inheritance.py) — Contoh kode inheritance.
* **[Package Managers](./src/03PackageManagers)**
  * [INDEX](./src/03PackageManagers/00INDEX.md) — Daftar isi Package Managers.
  * [Package Manager](./src/03PackageManagers/PackageManager.md) — Pengenalan package manager, PyPI, pip, venv, dan alat lain.
  * **PM**
    * [PyPI](./src/03PackageManagers/PM/01PyPI.md) — Gudang package Python: mencari, memasang, versi, unggah package, dan keamanan.
    * [pip](./src/03PackageManagers/PM/02Pip.md) — Package manager standar Python: install, requirements, cache, dan venv.
    * [Conda](./src/03PackageManagers/PM/03Conda.md) — Package dan environment manager lintas bahasa, channel, dan `environment.yml`.
    * [uv](./src/03PackageManagers/PM/04uv.md) — Pengganti pip yang sangat cepat, mode proyek, dan `uvx`.
    * [Poetry](./src/03PackageManagers/PM/05Poetry.md) — Manajemen dependensi, `pyproject.toml`, `poetry.lock`, build, dan publish.
    * [PDM](./src/03PackageManagers/PM/06PDM.md) — Package manager modern dengan PEP 582, `pyproject.toml`, dan `pdm.lock`.
* **[Common Packages](./src/04CommonPackages)**
  * [INDEX](./src/04CommonPackages/00INDEX.md) — Daftar isi Common Packages.
  * [Common Packages](./src/04CommonPackages/CommonPackages.md) — Package populer per kebutuhan dan cara memilihnya.
    * [CODE](./src/04CommonPackages/CommonPackages.py) — Contoh kode common packages.
  * [pyproject.toml](./src/04CommonPackages/Configuration/pyproject.md) — Struktur `pyproject.toml`: metadata, dependensi, scripts, dan `[tool.*]`.
    * [CONTOH](./src/04CommonPackages/Configuration/example/pyproject.toml) — Contoh lengkap file `pyproject.toml`.
* **[List Comprehensions](./src/05ListComprehensions)**
  * [INDEX](./src/05ListComprehensions/00INDEX.md) — Daftar isi List Comprehensions.
  * [List Comprehensions](./src/05ListComprehensions/ListComprehensions.md) — Dasar list comprehension, filter `if`, `if/else`, nested loop, dan dict/set.
    * [CODE](./src/05ListComprehensions/ListComprehensions.py) — Contoh kode list comprehension.
* **[Generator Expressions](./src/06GeneratorExpressions)**
  * [INDEX](./src/06GeneratorExpressions/00INDEX.md) — Daftar isi Generator Expressions.
  * [Generator Expressions](./src/06GeneratorExpressions/GeneratorExpression.md) — Bentuk dasar, lazy, hemat memori, dan dipakai di `sum`/`any`/`all`.
    * [CODE](./src/06GeneratorExpressions/GeneratorExpression.py) — Contoh kode generator expression.
* **[Paradigms](./src/07Paradigms)**
  * [INDEX](./src/07Paradigms/00INDEX.md) — Daftar isi Paradigms.
  * [Paradigms](./src/07Paradigms/Paradigms.md) — Prosedural, fungsional, OOP, dan menggabungkan paradigma.
    * [CODE](./src/07Paradigms/Paradigms.py) — Contoh kode tiga paradigma pada masalah yang sama.
* **[Context Manager](./src/08ContextManager)**
  * [INDEX](./src/08ContextManager/00INDEX.md) — Daftar isi Context Manager.
  * [Context Manager](./src/08ContextManager/ContextManager.md) — `with`, `__enter__`/`__exit__`, `@contextmanager`, `suppress`, `closing`, dan `ExitStack`.
    * [CODE](./src/08ContextManager/ContextManager.py) — Contoh kode context manager.
* **[Learn a Framework](./src/09Learn-a-Framework)**
  * [INDEX](./src/09Learn-a-Framework/00INDEX.md) — Daftar isi Learn a Framework.
  * [Learn a Framework](./src/09Learn-a-Framework/00INTRO.md) — Pengenalan framework, framework vs library, jenis, dan cara belajar.
  * **Synchronous**
    * [Plotly Dash](./src/09Learn-a-Framework/Synchronous/Modules/Plotly-Dash.md) — Dashboard interaktif dengan Plotly Dash: layout, komponen, callback.
      * [CODE](./src/09Learn-a-Framework/Synchronous/Modules/Plotly-Dash.py) — Contoh kode Plotly Dash.
    * [Pyramid](./src/09Learn-a-Framework/Synchronous/Modules/Pyramid.md) — Framework web sinkron: Configurator, route, view, dan renderer.
      * [CODE](./src/09Learn-a-Framework/Synchronous/Modules/Pyramid.py) — Contoh kode Pyramid.
  * **Asynchronous**
    * [aiohttp](./src/09Learn-a-Framework/Asynchronous/Modules/aiohttp.md) — Client HTTP dan server web async dengan `async`/`await`.
      * [CODE](./src/09Learn-a-Framework/Asynchronous/Modules/aiohttp.py) — Contoh kode aiohttp.
    * [Sanic](./src/09Learn-a-Framework/Asynchronous/Modules/Sanic.md) — Framework web async: handler `async`, Blueprint, middleware, dan server cepat.
      * [CODE](./src/09Learn-a-Framework/Asynchronous/Modules/Sanic.py) — Contoh kode Sanic.
    * [Tornado](./src/09Learn-a-Framework/Asynchronous/Modules/Tornado.md) — Server dan framework async: `RequestHandler`, routing, dan WebSocket.
      * [CODE](./src/09Learn-a-Framework/Asynchronous/Modules/Tornado.py) — Contoh kode Tornado.
    * [gevent](./src/09Learn-a-Framework/Asynchronous/Modules/gevent.md) — Concurrency dengan greenlet, monkey patching, dan server WSGI.
      * [CODE](./src/09Learn-a-Framework/Asynchronous/Modules/gevent.py) — Contoh kode gevent.
  * **Asynchronous+Synchronous**
    * [Django](./src/09Learn-a-Framework/Asynchronous+Synchronous/Modules/Django.md) — Framework lengkap: MVT, ORM, admin, template, dan dukungan async.
      * [CODE](./src/09Learn-a-Framework/Asynchronous+Synchronous/Modules/Django.py) — Contoh kode Django.
    * [FastAPI](./src/09Learn-a-Framework/Asynchronous+Synchronous/Modules/FastAPI.md) — API async modern: Pydantic, `HTTPException`, dan dokumentasi otomatis.
      * [CODE](./src/09Learn-a-Framework/Asynchronous+Synchronous/Modules/FastAPI.py) — Contoh kode FastAPI.
    * [Flask](./src/09Learn-a-Framework/Asynchronous+Synchronous/Modules/Flask.md) — Framework sinkron minimalis: route, request, `jsonify`, Blueprint, dan error handler.
      * [CODE](./src/09Learn-a-Framework/Asynchronous+Synchronous/Modules/Flask.py) — Contoh kode Flask.
* **[Concurrency](./src/10Concurrency)**
  * [INDEX](./src/10Concurrency/00INDEX.md) — Daftar isi Concurrency.
  * [INTRO](./src/10Concurrency/00INTRO.md) — Pengenalan concurrency, parallelism, GIL, dan pilihan pendekatan.
  * [Asynchrony](./src/10Concurrency/Asynchrony.md) — Dasar `asyncio`: coroutine, `gather`, `TaskGroup`, timeout, Queue, async iterator, dan `to_thread`.
    * [CODE](./src/10Concurrency/Asynchrony.py) — Contoh kode asyncio.
  * [GIL](./src/10Concurrency/GIL.md) — Global Interpreter Lock: dampak ke threading, I/O, Lock, dan free-threaded build.
    * [CODE](./src/10Concurrency/GIL.py) — Contoh kode GIL: CPU-bound vs I/O-bound, Lock.
  * [MultiProcessing](./src/10Concurrency/MultiProcessing.md) — `Process`, `Pool`, `ProcessPoolExecutor`, `Queue`, `Pipe`, dan shared memory.
    * [CODE](./src/10Concurrency/MultiProcessing.py) — Contoh kode multiprocessing.
  * [Threading](./src/10Concurrency/Threading.md) — `Thread`, `Lock`, `RLock`, `Semaphore`, `Event`, `Barrier`, `Queue`, dan `ThreadPoolExecutor`.
    * [CODE](./src/10Concurrency/Threading.py) — Contoh kode threading.
  * [Pipenv](./src/10Concurrency/Environments/Pipenv.md) — Virtualenv dan dependensi dalam satu alur: `Pipfile`, `Pipfile.lock`, dev/prod, dan `.env`.
  * [pyenv](./src/10Concurrency/Environments/pyenv.md) — Manajemen beberapa versi Python: instalasi, `global`/`local`/`shell`, shim, dan `.python-version`.
  * [virtualenv](./src/10Concurrency/Environments/virtualenv.md) — Virtual environment tradisional: membuat, mengaktifkan, `requirements.txt`, dan perbandingan dengan `venv`.
* **[Static Typing](./src/11StaticTyping)**
  * [INDEX](./src/11StaticTyping/00INDEX.md) — Daftar isi Static Typing.
  * [INTRO](./src/11StaticTyping/00INTRO.md) — Pengenalan static typing: anotasi tipe, `Optional`/`Union`, `TypedDict`, `dataclass`, `mypy`/`pyright`/`pyre`, Pydantic, dan CI.
  * [mypy](./src/11StaticTyping/Modules/mypy.md) — Static type checker: instalasi, menjalankan, anotasi, `Optional`, `Protocol`, `Callable`, konfigurasi, `# type: ignore`, dan CI.
    * [CODE](./src/11StaticTyping/Modules/mypy.py) — Contoh kode anotasi tipe untuk mypy.
  * [Pydantic](./src/11StaticTyping/Modules/Pydantic.md) — Validasi data saat runtime: `BaseModel`, `Field`, model bersarang, validator, `ValidationError`, `model_dump`, JSON, dan integrasi FastAPI.
    * [CODE](./src/11StaticTyping/Modules/Pydantic.py) — Contoh kode Pydantic dengan fallback validasi manual.
  * [Pyre](./src/11StaticTyping/Modules/pyre.md) — Static type checker dari Meta: instalasi, `pyre init`/`check`/`query`, mode `# pyre-strict`, anotasi tipe, `# pyre-ignore`, dan CI.
    * [CODE](./src/11StaticTyping/Modules/pyre.py) — Contoh kode anotasi tipe untuk pyre.
  * [Pyright](./src/11StaticTyping/Modules/pyright.md) — Static type checker dari Microsoft: instalasi, `pyrightconfig.json`, mode pemeriksaan, `Literal`, `# type: ignore`, stub, CI, dan `basedpyright`.
    * [CODE](./src/11StaticTyping/Modules/pyright.py) — Contoh kode anotasi tipe untuk pyright.
  * [typing](./src/11StaticTyping/Modules/typing.md) — Modul `typing`: `Any`, `Union`/`Optional`, `Callable`, `TypeVar`/`Generic`, `Protocol`, `TypedDict`, `Literal`, `Final`, `Annotated`, alias tipe, dan introspeksi.
    * [CODE](./src/11StaticTyping/Modules/typing.py) — Contoh kode modul `typing`.
* **[Code Formatting](./src/12CodeFormatting)**
  * [INDEX](./src/12CodeFormatting/00INDEX.md) — Daftar isi Code Formatting.
  * [INTRO](./src/12CodeFormatting/00INTRO.md) — Pengenalan code formatting: PEP 8, formatter vs linter, Black/Ruff/YAPF, `pyproject.toml`, pre-commit, dan CI.
  * [Black](./src/12CodeFormatting/black.md) — Formatter otomatis: instalasi, perintah dasar, aturan gaya, `# fmt: off`, konfigurasi `pyproject.toml`, editor, pre-commit, dan CI.
  * [Ruff](./src/12CodeFormatting/ruff.md) — Linter dan formatter cepat: `ruff check`, `ruff format`, kode aturan, konfigurasi `pyproject.toml`, `# noqa`, editor, pre-commit, dan CI.
  * [YAPF](./src/12CodeFormatting/yapf.md) — Formatter dengan banyak opsi gaya: `yapf -i`, pilihan `--style`, konfigurasi `[tool.yapf]`, `# yapf: disable`, editor, pre-commit, dan CI.
  * [Sphinx](./src/12CodeFormatting/Documentation/Sphinx.md) — Dokumentasi dengan Sphinx: `sphinx-quickstart`, `conf.py`, reStructuredText, `autodoc`, `napoleon`, tema, MyST, Read the Docs, dan CI.
* **[File Handling](./src/13FileHandling)**
  * [INDEX](./src/13FileHandling/00INDEX.md) — Daftar isi File Handling.
  * [FileHandling](./src/13FileHandling/FileHandling.md) — Membaca dan menulis file: `open`/`with`, mode, encoding, JSON, CSV, `pathlib`, file biner, dan error.
    * [CODE](./src/13FileHandling/FileHandling.py) — Contoh kode file handling.
  * [glob](./src/13FileHandling/glob.md) — Pencarian file dengan pola: `*`, `?`, `[]`, `**` rekursif, `root_dir`, `iglob`, `glob.escape`, dan perbandingan dengan `pathlib`.
    * [CODE](./src/13FileHandling/glob.py) — Contoh kode modul `glob`.
* **[Testing](./src/14Testing)**
  * [INDEX](./src/14Testing/00INDEX.md) — Daftar isi Testing.
  * [Testing](./src/14Testing/Testing.md) — Pengenalan testing: jenis test, pola arrange–act–assert, `assert`, `unittest`, `pytest`, fixture, parametrize, `doctest`, `tox`, coverage, dan praktik test yang baik.
    * [CODE](./src/14Testing/Testing.py) — Contoh kode testing.
  * [doctest](./src/14Testing/doctest/doctest.md) — Menguji contoh di docstring: menulis `>>>`, menjalankan dengan `testmod`/`testfile`, direktif (`+ELLIPSIS`, `+SKIP`, dll.), integrasi dengan `unittest`, dan kesalahan umum.
    * [example/](./src/14Testing/doctest/example) — Contoh penggunaan doctest.
  * [pytest](./src/14Testing/pytest/pytest.md) — Framework test populer: instalasi, menjalankan, `assert`, fixture, parametrize, mark, conftest, monkeypatch, tmp_path, capsys, konfigurasi, dan plugin.
    * [example/](./src/14Testing/pytest/example) — Contoh penggunaan pytest.
  * [tox](./src/14Testing/tox/tox.md) — Otomatisasi test di banyak versi Python: instalasi, `tox.ini`, `pyproject.toml`, envlist, factor/matrix, variabel lingkungan, paralel, dan CI.
    * [example/](./src/14Testing/tox/example) — Contoh penggunaan tox.
  * [unittest-pyUnit](./src/14Testing/unittest-pyUnit/unittest-pyUnit.md) — Framework test bawaan Python: `TestCase`, method assert, `setUp`/`tearDown`, `subTest`, skip/xfail, `unittest.mock`, discovery, dan perbandingan dengan pytest.
    * [example/](./src/14Testing/unittest-pyUnit/example) — Contoh penggunaan unittest.

## 🌐 Website

Situs TypeScript ada di folder [`docs/`](./docs). Stack: Vite 6, React 19, TypeScript 5, `marked` untuk render Markdown, `highlight.js` untuk pewarnaan kode Python, routing hash bawaan browser (tanpa react-router).

Situs membaca semua file `.md` dan `.py` dari folder `src` saat build melalui `import.meta.glob` di `docs/src/content.ts`. File `.md` dan pasangan `.py` dengan nama sama digabung jadi satu halaman. Base path `./` membuat situs aman di subpath GitHub Pages (`/<repo>/`).

### Struktur folder `docs/`

```text
docs/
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
cd docs
npm install
npm run dev       # server pengembangan (Vite)
```

Perintah lain:

| Perintah | Fungsi |
| --- | --- |
| `npm run dev` | Jalankan server pengembangan |
| `npm run build` | Cek tipe (`tsc -b`) lalu build ke `docs/dist/` |
| `npm run preview` | Lihat hasil build secara lokal |

### Deploy ke GitHub Pages

Aktifkan: **Settings → Pages → Build and deployment → Source: GitHub Actions**. Workflow di [`.github/workflows/pages.yml`](./.github/workflows/pages.yml) berjalan pada push ke `main`:

1. `actions/checkout@v4` dan `actions/setup-node@v4` (Node 20, cache npm).
2. `npm ci --prefix docs` lalu `npm run build --prefix docs`.
3. `actions/upload-pages-artifact@v3` untuk folder `docs/dist`.
4. `actions/deploy-pages@v4` untuk menerbitkan situs.

### Tambah materi baru

Buat file `.md`, atau pasangan `.md` + `.py`, di `src`. Push ke `main`. Tidak perlu ubah kode website. Situs akan memuat file itu sendiri saat build berikutnya.

### Catatan

* `docs/node_modules/` dan `docs/dist/` tidak masuk git (lihat [`docs/.gitignore`](./docs/.gitignore)).
* Ada peringatan ukuran chunk JS di atas 500 kB saat build, tetapi build tetap lolos.
* Situs belum diterbitkan. Aktifkan GitHub Pages lalu push agar situs online.

## Cara Menjalankan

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
