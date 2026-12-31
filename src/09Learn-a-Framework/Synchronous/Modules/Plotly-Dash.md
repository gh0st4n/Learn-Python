# Plotly Dash

**Plotly Dash** adalah framework Python untuk membuat aplikasi web analitik dan dashboard interaktif. Dengan Dash, kamu bisa membuat grafik yang bisa diklik dan difilter di browser, tanpa perlu belajar HTML, CSS, atau JavaScript secara mendalam.

Dash dibangun di atas **Plotly** (library grafik) dan **React** (di balik layar). Kodenya tetap Python.

Contoh lengkap yang bisa langsung dijalankan ada di [Plotly-Dash.py](./Plotly-Dash.py). Materi sinkron ada di [../00INDEX.md](../00INDEX.md).

## Memasang Dash

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install dash plotly pandas
```

| Package | Kegunaan |
| --- | --- |
| `dash` | Framework dashboard |
| `plotly` | Membuat grafik |
| `pandas` | Mengolah tabel data (opsional tetapi sering dipakai) |

## Tiga Komponen Utama

| Komponen | Arti | Contoh |
| --- | --- | --- |
| **Layout** | Tampilan halaman | `app.layout` |
| **Komponen** | Elemen tampilan | `html.Div`, `dcc.Graph`, `dcc.Dropdown` |
| **Callback** | Logika interaksi | `@app.callback` |

`html` menyediakan tag HTML (`Div`, `H1`, `P`, `Table`). `dcc` (*Dash Core Components*) menyediakan komponen interaktif (`Graph`, `Dropdown`, `Slider`, `Input`).

## Aplikasi Paling Kecil

```python
# app.py
from dash import Dash, html, dcc
import plotly.express as px

data = px.data.iris()
fig = px.scatter(data, x="sepal_width", y="sepal_length", color="species")

app = Dash(__name__)
app.layout = html.Div([
    html.H1("Dashboard Pertama"),
    dcc.Graph(figure=fig),
])

if __name__ == "__main__":
    app.run(debug=True)
```

Jalankan:

```bash
python3 app.py
```

Buka <http://127.0.0.1:8050> di browser.

## Layout

Layout adalah susunan komponen. Biasanya dibungkus `html.Div` berisi list komponen.

```python
app.layout = html.Div([
    html.H1("Dashboard Penjualan"),
    dcc.Dropdown(
        id="pilih-kategori",
        options=[
            {"label": "Semua", "value": "Semua"},
            {"label": "Elektronik", "value": "Elektronik"},
            {"label": "Pakaian", "value": "Pakaian"},
        ],
        value="Semua",
    ),
    dcc.Graph(id="grafik-omzet"),
])
```

| Atribut | Penting untuk |
| --- | --- |
| `id` | Menghubungkan komponen dengan callback |
| `options` | Pilihan dropdown |
| `value` | Nilai awal |
| `figure` | Grafik yang ditampilkan `dcc.Graph` |

## Grafik dengan Plotly

```python
import plotly.express as px

penjualan = [
    {"bulan": "Jan", "kategori": "Elektronik", "omzet": 12_000_000},
    {"bulan": "Feb", "kategori": "Elektronik", "omzet": 15_000_000},
    {"bulan": "Jan", "kategori": "Pakaian", "omzet": 5_000_000},
]

fig = px.bar(
    penjualan,
    x="bulan",
    y="omzet",
    color="kategori",
    title="Omzet per Kategori",
)
```

| Grafik | Fungsi Plotly Express |
| --- | --- |
| Batang | `px.bar` |
| Garis | `px.line` |
| Sebar | `px.scatter` |
| Lingkaran | `px.pie` |
| Histogram | `px.histogram` |

## Callback: Membuat Interaktif

Callback adalah fungsi yang dijalankan otomatis saat pengguna mengubah komponen. Callback menghubungkan `Input` (pemicu) ke `Output` (yang diubah).

```python
from dash import Input, Output

@app.callback(
    Output("grafik-omzet", "figure"),   # yang diubah
    Input("pilih-kategori", "value"),    # pemicu
)
def perbarui_grafik(kategori):
    data = penjualan if kategori == "Semua" else [
        b for b in penjualan if b["kategori"] == kategori
    ]
    return px.bar(data, x="bulan", y="omzet", color="kategori",
                  title=f"Omzet Kategori: {kategori}")
```

| Bagian | Arti |
| --- | --- |
| `Output("grafik-omzet", "figure")` | Ubah properti `figure` milik komponen ber-`id` `grafik-omzet` |
| `Input("pilih-kategori", "value")` | Dipicu saat `value` dropdown berubah |
| Parameter fungsi | Nilai `Input` dikirim berurutan |
| Nilai kembali | Harus sesuai jumlah `Output` |

Aturan callback:

* Setiap `Input` yang dipakai harus punya `id` di layout.
* Nama fungsi callback bebas; yang penting decoratornya.
* Satu callback boleh punya beberapa `Output` dan `Input`.
* Ada juga `State` untuk nilai yang dibaca tanpa memicu callback.

## Callback dengan Beberapa Input

```python
@app.callback(
    Output("grafik", "figure"),
    Input("pilih-kategori", "value"),
    Input("pilih-bulan", "value"),
)
def perbarui(kategori, bulan):
    data = penjualan
    if kategori != "Semua":
        data = [b for b in data if b["kategori"] == kategori]
    if bulan:
        data = [b for b in data if b["bulan"] in bulan]
    return px.bar(data, x="bulan", y="omzet", color="kategori")
```

## Menjalankan dan Debug

```python
if __name__ == "__main__":
    app.run(debug=True, port=8050)
```

| Atribut | Fungsi |
| --- | --- |
| `debug=True` | Muat ulang otomatis saat kode berubah |
| `port=8050` | Port server (default 8050) |
| `host="0.0.0.0"` | Bisa diakses dari perangkat lain di jaringan |

Mode debug jangan dipakai di produksi.

## Struktur Proyek

```text
dashboard/
├── app.py            # layout + callback
├── data.py           # data contoh atau pembaca CSV
├── assets/
│   └── style.css     # CSS tambahan (dimuat otomatis)
└── requirements.txt
```

Folder `assets/` dibaca otomatis oleh Dash.

## Alur Kerja

1. Siapkan data (list dict, DataFrame, atau baca CSV).
2. Buat layout berisi judul, filter, dan `dcc.Graph`.
3. Buat callback yang mengembalikan `figure`.
4. Jalankan `python3 app.py`, buka <http://127.0.0.1:8050>.
5. Ubah filter di browser, lihat grafik berubah.

## Kapan Pakai Dash?

| Kebutuhan | Pilihan |
| --- | --- |
| Dashboard interaktif berbasis data | Dash |
| Grafik statis untuk laporan | Plotly + HTML, matplotlib |
| API JSON untuk frontend sendiri | Flask / FastAPI |
| Web dengan login dan database kompleks | Django |
| Aplikasi web tanpa banyak grafik | Flask |

## Kesalahan yang Sering Terjadi

* **Lupa mengisi `id` di komponen** → callback tidak bisa menemukan komponen dan menampilkan error.
* **`id` berbeda antara layout dan callback** → callback tidak pernah terpanggil.
* **Nama fungsi callback tidak penting, tetapi jumlah `Output`/`Input` harus cocok** → error `Callback error` di browser.
* **Mengembalikan `figure` yang salah tipe** → grafik kosong. Kembalikan objek dari `px.*` atau `go.Figure`.
* **Menjalankan Dash tanpa venv** → versi package bercampur.
* **Mengira callback dijalankan saat aplikasi dimulai** → callback baru berjalan saat input berubah atau halaman dimuat.
* **Menaruh logika berat di callback** → dashboard lambat. Saring data seminimal mungkin.
* **Debug mode di server publik** → celah keamanan. Matikan di produksi.

---

<div align="center">
    <a href="https://gh0st4n.my.id">@Gh0sT4n</a>
</div>
