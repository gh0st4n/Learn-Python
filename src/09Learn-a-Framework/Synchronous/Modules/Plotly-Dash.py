"""
Plotly-Dash.py — contoh kode untuk catatan src/09Learn-a-Framework/Synchronous/Modules/Plotly-Dash.md

Mencakup: data contoh, figure Plotly, layout Dash, callback
(interaksi), dan cara menjalankan aplikasi.

Dash dan Plotly tidak wajib terpasang untuk menjalankan file ini.
Jika belum ada, file ini menampilkan panduan dan demo logika
tanpa server.

Pasang dulu jika ingin menjalankan aplikasi:
    python3 -m pip install dash plotly pandas

Jalankan demo:
    python3 "src/09Learn-a-Framework/Synchronous/Modules/Plotly-Dash.py"

Jalankan server (setelah Dash terpasang):
    python3 "src/09Learn-a-Framework/Synchronous/Modules/Plotly-Dash.py" --run
"""

import sys


def judul(teks):
    """Membantu memisahkan setiap bagian output."""
    print("\n" + "=" * 50)
    print(teks)
    print("=" * 50)


# =========================================================
# 0. Cek apakah Dash dan Plotly tersedia
# =========================================================
try:
    import dash
    from dash import Input, Output, dcc, html
    import plotly.express as px

    DASH_ADA = True
except ImportError:
    DASH_ADA = False

print("Dash terpasang?", DASH_ADA)
if not DASH_ADA:
    print("Pasang dengan: python3 -m pip install dash plotly pandas")


# =========================================================
# 1. Data contoh (murni Python, tanpa library)
# =========================================================
judul("1. Data Contoh")

penjualan = [
    {"bulan": "Jan", "kategori": "Elektronik", "omzet": 12_000_000},
    {"bulan": "Feb", "kategori": "Elektronik", "omzet": 15_000_000},
    {"bulan": "Mar", "kategori": "Elektronik", "omzet": 11_000_000},
    {"bulan": "Jan", "kategori": "Pakaian", "omzet": 5_000_000},
    {"bulan": "Feb", "kategori": "Pakaian", "omzet": 7_000_000},
    {"bulan": "Mar", "kategori": "Pakaian", "omzet": 9_000_000},
]

for baris in penjualan[:2]:
    print("data            :", baris)


def total_per_kategori(data):
    """Jumlahkan omzet per kategori."""
    total = {}
    for baris in data:
        total[baris["kategori"]] = total.get(baris["kategori"], 0) + baris["omzet"]
    return total


print("total kategori  :", total_per_kategori(penjualan))


# =========================================================
# 2. Logika callback: filter berdasarkan kategori
# =========================================================
judul("2. Logika Callback (tanpa Dash)")

def filter_kategori(data, kategori):
    """Fungsi murni: sama dengan isi callback Dash nanti."""
    if kategori == "Semua":
        return data
    return [b for b in data if b["kategori"] == kategori]


print("filter Semua    :", len(filter_kategori(penjualan, "Semua")), "baris")
print("filter Pakaian  :", len(filter_kategori(penjualan, "Pakaian")), "baris")
print("omzet Pakaian   :", total_per_kategori(filter_kategori(penjualan, "Pakaian")))


# =========================================================
# 3. Figure Plotly
# =========================================================
judul("3. Figure Plotly")

if DASH_ADA:
    fig = px.bar(
        penjualan,
        x="bulan",
        y="omzet",
        color="kategori",
        title="Omzet per Kategori",
    )
    print("figure siap. Jumlah titik:", len(fig.data))
else:
    print("Plotly belum terpasang, bagian ini dilewati.")
    print("Kode aslinya:")
    print('  fig = px.bar(data, x="bulan", y="omzet", color="kategori")')


# =========================================================
# 4. Layout dan callback Dash
# =========================================================
judul("4. Layout dan Callback Dash")

def buat_layout():
    """Susun tampilan dashboard."""
    return html.Div([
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


def buat_aplikasi():
    """Buat objek Dash dan daftarkan callback."""
    app = dash.Dash(__name__)
    app.layout = buat_layout()          # layout = tampilan halaman

    # Callback: nama fungsi bebas, penentuannya lewat decorator.
    @app.callback(
        Output("grafik-omzet", "figure"),   # yang diubah
        Input("pilih-kategori", "value"),    # pemicu
    )
    def perbarui_grafik(kategori):
        data = filter_kategori(penjualan, kategori)
        fig = px.bar(data, x="bulan", y="omzet", color="kategori",
                     title=f"Omzet Kategori: {kategori}")
        return fig

    return app


if DASH_ADA:
    app = buat_aplikasi()
    print("Aplikasi Dash dibuat:", type(app).__name__)
    print("Layout berisi      :", len(app.layout.children), "komponen")
    print("Jalankan server    : python3 Plotly-Dash.py --run")
else:
    print("Dash belum terpasang, layout dan callback dilewati.")
    print("Struktur aplikasi:")
    print("  app = dash.Dash(__name__)")
    print("  app.layout = html.Div([html.H1(...), dcc.Dropdown(...), dcc.Graph(...)])")
    print("  @app.callback(Output('grafik-omzet', 'figure'), Input('pilih-kategori', 'value'))")
    print("  def perbarui_grafik(kategori): ... return fig")


# =========================================================
# 5. Menjalankan aplikasi
# =========================================================
judul("5. Menjalankan Aplikasi")

if DASH_ADA and "--run" in sys.argv:
    print("Server Dash berjalan di http://127.0.0.1:8050")
    app.run(debug=True, port=8050)
elif DASH_ADA:
    print("Servernya tidak dijalankan otomatis.")
    print("Jalankan: python3 Plotly-Dash.py --run")
else:
    print("Demo selesai tanpa server karena Dash belum terpasang.")
    print("Setelah terpasang, jalankan:")
    print("  python3 Plotly-Dash.py          # demo, tanpa server")
    print("  python3 Plotly-Dash.py --run    # jalankan server di port 8050")
