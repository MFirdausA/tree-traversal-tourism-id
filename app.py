import html
import sys
import matplotlib.pyplot as plt
import streamlit as st
from adt.tree_node import InfoWisata, build_tourism_tree
from services.benchmark import (
    jalankan_benchmark_multi_ukuran,
    jalankan_traversal_tunggal,
)
from services.dataset_loader import load_and_scale_dataset

# Menaikkan batas rekursi Python agar mampu menguji n = 10.000 pada Worst-Case Skewed Tree
sys.setrecursionlimit(30000)

st.set_page_config(
    page_title="Tubes AKA — Binary Tree Traversal O(n)",
    page_icon="🌳",
    layout="wide",
)


def render_html_table(rows: list[dict], max_height: int = 380) -> None:
    """Merender tabel HTML responsif tanpa bergantung pada pandas maupun pyarrow."""
    if not rows:
        st.warning("Tidak ada data untuk ditampilkan.")
        return

    headers = list(rows[0].keys())
    header_html = "".join(
        f"<th style='text-align:left; padding:8px 12px; border-bottom:2px solid rgba(128,128,128,0.35); "
        f"position:sticky; top:0; background-color:var(--background-color, #0e1117); z-index:1;'>"
        f"{html.escape(str(h))}</th>"
        for h in headers
    )

    body_rows = []
    for row in rows:
        cells = "".join(
            f"<td style='padding:7px 12px; border-bottom:1px solid rgba(128,128,128,0.18);'>"
            f"{html.escape('-' if row[h] is None else str(row[h]))}</td>"
            for h in headers
        )
        body_rows.append(f"<tr>{cells}</tr>")

    table_html = f"""
    <div style="max-height:{max_height}px; overflow-y:auto; border:1px solid rgba(128,128,128,0.25); border-radius:8px;">
        <table style="width:100%; border-collapse:collapse; font-size:0.9rem;">
            <thead><tr>{header_html}</tr></thead>
            <tbody>{''.join(body_rows)}</tbody>
        </table>
    </div>
    """
    st.markdown(table_html, unsafe_allow_html=True)


# ==========================================
# FITUR 1: ANTARMUKA UTAMA
# ==========================================
st.title("🌳 Analisis Kompleksitas Algoritma: Traversal Pohon Biner O(n)")
st.markdown(
    """
    **Studi Kasus:** Navigasi Katalog Hierarki Wilayah Wisata (*Provinsi > Kabupaten/Kota > Destinasi*) 
    menggunakan **Indonesia Tourism Destination Dataset (Kaggle)** dengan representasi **Left-Child Right-Sibling (LCRS)**.
    """
)

# ==========================================
# FITUR 2 & 3: SIDEBAR PILIHAN METODE & INPUT SIZE
# ==========================================
with st.sidebar:
    st.header("⚙️ Parameter Pengujian")

    pilihan_metode = st.radio(
        "1. Pilih Metode Eksekusi (Katalog):",
        options=["Iteratif", "Rekursif"],
        index=0,
        help="Membandingkan penelusuran berbasis Explicit Stack (Iteratif) vs Call Stack (Rekursif).",
    )

    pilihan_traversal = st.selectbox(
        "2. Pilih Jenis Traversal O(n):",
        options=["Preorder", "Inorder", "Postorder"],
        index=0,
    )

    pilihan_skenario = st.selectbox(
        "3. Pilih Skenario Bentuk Pohon:",
        options=["NORMAL", "BEST_CASE", "WORST_CASE"],
        index=0,
        help=(
            "NORMAL: Distribusi asli dataset | "
            "BEST_CASE: Tersebar merata di 10 Provinsi & 50 Kota | "
            "WORST_CASE: Semua n destinasi dalam 1 Kota (Skewed Tree O(n))"
        ),
    )

    input_n = st.slider(
        "4. Tentukan Ukuran Masukan Destinasi (n):",
        min_value=1,
        max_value=10000,
        value=437,
        step=1,
    )

    jumlah_ulang = st.number_input(
        "Jumlah Pengulangan Timer (Rata-rata):",
        min_value=1,
        max_value=50,
        value=10,
    )

    tombol_jalankan = st.button(
        "🚀 Jalankan Analisis & Benchmark", type="primary", use_container_width=True
    )

# ==========================================
# EKSEKUSI & PENYIMPANAN KE SESSION STATE
# ==========================================
if tombol_jalankan or "hasil_tubes" not in st.session_state:
    data_wisata, sumber_dataset = load_and_scale_dataset(
        "data/tourism_with_id.csv", input_n, pilihan_skenario
    )
    root = build_tourism_tree(data_wisata)

    katalog_hasil: list[InfoWisata] = []
    status_katalog = "Sukses"
    try:
        total_visited = jalankan_traversal_tunggal(
            root, pilihan_metode, pilihan_traversal, True, katalog_hasil
        )
    except RecursionError:
        total_visited = 0
        status_katalog = "RecursionError (Kedalaman rekursi melebihi batas stack)"

    daftar_n = sorted(list({1, 10, 50, 100, 500, 1000, 2500, 5000, 10000, input_n}))
    tabel_benchmark = jalankan_benchmark_multi_ukuran(
        "data/tourism_with_id.csv",
        daftar_n,
        pilihan_traversal,
        pilihan_skenario,
        ulang=int(jumlah_ulang),
    )

    st.session_state["hasil_tubes"] = {
        "sumber_dataset": sumber_dataset,
        "metode": pilihan_metode,
        "traversal": pilihan_traversal,
        "skenario": pilihan_skenario,
        "input_n": input_n,
        "total_visited": total_visited,
        "status_katalog": status_katalog,
        "katalog_hasil": katalog_hasil,
        "tabel_benchmark": tabel_benchmark,
    }

state = st.session_state["hasil_tubes"]
st.info(
    f"**Sumber Data Aktif:** {state['sumber_dataset']} | **Skenario Uji:** `{state['skenario']}`"
)

# Ringkasan Metrik Struktur Pohon
col1, col2, col3, col4 = st.columns(4)
jml_prov = sum(1 for x in state["katalog_hasil"] if x.level == "PROVINSI")
jml_kab = sum(1 for x in state["katalog_hasil"] if x.level == "KABUPATEN")
jml_dest = sum(1 for x in state["katalog_hasil"] if x.level == "DESTINASI")

col1.metric("Total Simpul Pohon (V)", f"{state['total_visited']:,}")
col2.metric("Jumlah Provinsi", f"{jml_prov}")
col3.metric("Jumlah Kabupaten/Kota", f"{jml_kab}")
col4.metric("Jumlah Destinasi (n)", f"{jml_dest:,}")

st.divider()

# ==========================================
# FITUR 4 & 5: TABEL & GRAFIK PERBANDINGAN RUNNING TIME
# ==========================================
st.subheader(f"📊 Perbandingan Efisiensi: {state['traversal']} Iteratif vs Rekursif")

rows_bench = [
    {
        "Ukuran Input (n)": r.ukuran_n,
        "Total Simpul Pohon": r.total_node_pohon,
        "Iteratif (μs)": r.waktu_iteratif_us,
        "Rekursif (μs)": r.waktu_rekursif_us,
        "Selisih Waktu (μs)": r.selisih_us,
        "Status Rekursif": r.status_rekursif,
    }
    for r in state["tabel_benchmark"]
]

col_tabel, col_grafik = st.columns([1.1, 1.2])

with col_tabel:
    st.markdown("**Tabel Perbandingan Running Time (Mikrodetik / μs)**")
    render_html_table(rows_bench, max_height=410)

with col_grafik:
    st.markdown("**Visualisasi Kurva Pertumbuhan Waktu Eksekusi O(n)**")
    ukuran_x = [r.ukuran_n for r in state["tabel_benchmark"]]
    waktu_iter_y = [r.waktu_iteratif_us for r in state["tabel_benchmark"]]

    # Filter titik valid untuk rekursif jika terjadi RecursionError di n besar
    rek_x = [
        r.ukuran_n
        for r in state["tabel_benchmark"]
        if r.waktu_rekursif_us is not None
    ]
    rek_y = [
        r.waktu_rekursif_us
        for r in state["tabel_benchmark"]
        if r.waktu_rekursif_us is not None
    ]

    fig, ax = plt.subplots(figsize=(8, 4.8))
    ax.plot(
        ukuran_x,
        waktu_iter_y,
        marker="o",
        linewidth=2,
        label=f"{state['traversal']} Iteratif (Explicit Stack)",
    )
    ax.plot(
        rek_x,
        rek_y,
        marker="s",
        linestyle="--",
        linewidth=2,
        label=f"{state['traversal']} Rekursif (Call Stack)",
    )
    ax.set_title(f"Running Time {state['traversal']} Traversal ({state['skenario']})")
    ax.set_xlabel("Ukuran Masukan Destinasi (n)")
    ax.set_ylabel("Waktu Eksekusi Rata-Rata (μs)")
    ax.grid(True, linestyle=":", alpha=0.6)
    ax.legend()
    st.pyplot(fig)

st.divider()

# ==========================================
# NAVIGASI KATALOG DESTINASI HASIL TRAVERSAL
# ==========================================
st.subheader(
    f"🗺️ Hasil Penelusuran Katalog ({state['traversal']} — Mode {state['metode']})"
)

if state["status_katalog"] != "Sukses":
    st.error(state["status_katalog"])
else:
    filter_level = st.multiselect(
        "Filter Level Hierarki Pohon yang Ditampilkan:",
        options=["ROOT", "PROVINSI", "KABUPATEN", "DESTINASI"],
        default=["PROVINSI", "KABUPATEN", "DESTINASI"],
    )

    data_tampil = [
        {
            "Urutan Kunjungan": idx + 1,
            "Level Node": item.level,
            "Provinsi": item.provinsi,
            "Kabupaten/Kota": item.kota,
            "Nama Simpul / Destinasi": item.nama,
            "Kategori": item.kategori,
            "Rating": item.rating if item.level == "DESTINASI" else "-",
            "Harga Tiket (Rp)": item.harga if item.level == "DESTINASI" else "-",
        }
        for idx, item in enumerate(state["katalog_hasil"])
        if item.level in filter_level
    ]

    if len(data_tampil) > 500:
        st.caption(
            f"Menampilkan 500 urutan pertama dari total {len(data_tampil):,} simpul agar peramban tetap ringan."
        )
        render_html_table(data_tampil[:500], max_height=420)
    else:
        render_html_table(data_tampil, max_height=420)