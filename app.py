import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1. Konfigurasi Halaman
st.set_page_config(
    page_title="Dewi Kandri - Dashboard Ekowisata 2025",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. Custom CSS Full Dark Mode Go Green (Terkunci Permanen ke Mode Gelap)
st.markdown("""
<style>
/* Latar Belakang Utama Gelap Bernuansa Hutan Malam */
.stApp, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {
    background-color: #07130e !important;
    color: #ecfdf5 !important;
}
.block-container {
    padding-top: 1.5rem;
    padding-bottom: 2.5rem;
    max-width: 1200px;
}

/* Sembunyikan tombol sidebar bawaan */
[data-testid="collapsedControl"] {
    display: none;
}

/* Warna Teks Umum */
.stApp p, .stApp span, .stApp label, .stApp div,
.stApp h1, .stApp h2, .stApp h3, .stApp h4,
div[data-testid="stMarkdownContainer"] p,
div[data-testid="stRadio"] label p,
div[data-testid="stSelectbox"] label p,
div[data-testid="stNumberInput"] label p,
div[data-testid="stMultiSelect"] label p {
    color: #ecfdf5 !important;
}

/* Styling Kotak Input (Selectbox, Number Input, Multiselect) */
div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div {
    background-color: #0d2118 !important;
    color: #ecfdf5 !important;
    border-color: #16a34a !important;
}
input {
    color: #ecfdf5 !important;
}
button[kind="secondary"] {
    background-color: #132e22 !important;
    color: #a7f3d0 !important;
    border-color: #16a34a !important;
}

/* Hero Banner Dark Emerald */
.hero-banner {
    background: linear-gradient(135deg, #042f24 0%, #065f46 55%, #0f5132 100%) !important;
    padding: 1.8rem 2.2rem;
    border-radius: 16px;
    margin-bottom: 1.25rem;
    box-shadow: 0 12px 28px rgba(0, 0, 0, 0.45);
    border: 1px solid #15803d;
    border-bottom: 5px solid #84cc16;
}
.hero-badge {
    display: inline-block;
    background-color: rgba(16, 185, 129, 0.16);
    border: 1px solid rgba(163, 230, 53, 0.5);
    color: #bef264 !important;
    padding: 0.3rem 0.85rem;
    border-radius: 999px;
    font-size: 0.8rem;
    font-weight: 600;
    margin-bottom: 0.7rem;
    line-height: 1.4;
}
.hero-title {
    font-size: clamp(1.5rem, 3vw, 2.1rem);
    font-weight: 800;
    margin: 0;
    line-height: 1.25;
    color: #ffffff !important;
}
.hero-title span {
    color: #bef264 !important;
}
.hero-tagline {
    font-size: 1rem;
    font-weight: 600;
    color: #d9f99d !important;
    margin-top: 0.4rem;
    margin-bottom: 0.6rem;
}
.hero-desc {
    font-size: 0.92rem;
    color: #d1fae5 !important;
    max-width: 920px;
    line-height: 1.6;
    margin: 0;
}

/* Styling Navigasi Tab Dark Mode */
.stTabs [data-baseweb="tab-list"] {
    gap: 0.75rem;
    background-color: #0d2118 !important;
    border: 1px solid #14532d;
    padding: 0.45rem;
    border-radius: 12px;
    margin-bottom: 1.25rem;
}
.stTabs [data-baseweb="tab"] {
    height: 44px;
    border-radius: 8px;
    padding: 0 1.25rem;
    font-weight: 700;
    background-color: transparent !important;
}
.stTabs [data-baseweb="tab"] p {
    color: #86efac !important;
    font-weight: 700 !important;
}
.stTabs [aria-selected="true"] {
    background-color: #16a34a !important;
}
.stTabs [aria-selected="true"] p {
    color: #ffffff !important;
}

/* Kotak Filter Tengah Dark Mode */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #0d2118 !important;
    border: 1px solid #166534 !important;
    border-left: 5px solid #22c55e !important;
    border-radius: 12px !important;
    padding: 0.75rem 1.1rem !important;
    box-shadow: 0 6px 16px rgba(0, 0, 0, 0.35);
    margin-bottom: 1.25rem;
}

/* Grid Responsif untuk Kartu KPI Dark Mode */
.kpi-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
    gap: 1rem;
    margin-bottom: 1.5rem;
}
.kpi-card {
    background-color: #0d2118 !important;
    border: 1px solid #14532d;
    border-top: 4px solid #22c55e;
    border-radius: 12px;
    padding: 1.15rem 1.25rem;
    box-shadow: 0 6px 16px rgba(0, 0, 0, 0.35);
    display: flex;
    flex-direction: column;
    justify-content: space-between;
}
.kpi-label {
    font-size: 0.8rem;
    font-weight: 700;
    color: #86efac !important;
    text-transform: uppercase;
    letter-spacing: 0.4px;
    margin-bottom: 0.4rem;
}
.kpi-value {
    font-size: clamp(1.3rem, 2vw, 1.65rem);
    font-weight: 800;
    color: #ffffff !important;
    line-height: 1.25;
    margin-bottom: 0.5rem;
    overflow-wrap: break-word;
}
.kpi-sub {
    font-size: 0.8rem;
    font-weight: 600;
    color: #bef264 !important;
    background-color: rgba(34, 197, 94, 0.14) !important;
    border: 1px solid rgba(34, 197, 94, 0.3);
    padding: 0.3rem 0.65rem;
    border-radius: 6px;
    line-height: 1.4;
    width: fit-content;
}

/* Grid Kartu Wisata (Tab 2) Dark Mode */
.wisata-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(310px, 1fr));
    gap: 1.15rem;
    margin-top: 0.75rem;
    margin-bottom: 1.5rem;
}
.wisata-card {
    background-color: #0d2118 !important;
    border: 1px solid #14532d;
    border-top: 5px solid #22c55e;
    border-radius: 14px;
    padding: 1.3rem 1.4rem;
    box-shadow: 0 6px 16px rgba(0, 0, 0, 0.35);
    display: flex;
    flex-direction: column;
    justify-content: space-between;
}
.wisata-cat {
    display: inline-block;
    font-size: 0.76rem;
    font-weight: 700;
    color: #bef264 !important;
    background-color: rgba(22, 163, 74, 0.25) !important;
    border: 1px solid #16a34a;
    padding: 0.22rem 0.65rem;
    border-radius: 999px;
    margin-bottom: 0.6rem;
    width: fit-content;
}
.wisata-title {
    font-size: 1.18rem;
    font-weight: 800;
    color: #ffffff !important;
    margin-bottom: 0.45rem;
    line-height: 1.3;
}
.wisata-desc {
    font-size: 0.9rem;
    color: #d1fae5 !important;
    line-height: 1.58;
    margin-bottom: 0.85rem;
}
.wisata-highlight {
    font-size: 0.82rem;
    font-weight: 600;
    color: #a7f3d0 !important;
    background-color: #07130e !important;
    border-left: 3px solid #22c55e;
    padding: 0.45rem 0.7rem;
    border-radius: 6px;
    line-height: 1.4;
}

/* Grid Responsif untuk Kartu Simulasi Kalkulator Dark Mode */
.sim-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
    gap: 0.9rem;
    margin-top: 0.75rem;
    margin-bottom: 1rem;
}
.sim-card {
    background-color: #0d2118 !important;
    border: 1px solid #14532d;
    border-left: 4px solid #22c55e;
    border-radius: 10px;
    padding: 0.95rem 1.1rem;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
}
.sim-label {
    font-size: 0.8rem;
    font-weight: 700;
    color: #86efac !important;
    margin-bottom: 0.3rem;
}
.sim-value {
    font-size: 1.25rem;
    font-weight: 800;
    color: #ffffff !important;
    overflow-wrap: break-word;
}
hr {
    border-color: #14532d !important;
}

/* Watermark & Footer Developed by Kelompok 1 */
.watermark-floating {
    position: fixed;
    bottom: 16px;
    right: 20px;
    background-color: rgba(13, 33, 24, 0.92);
    color: #bef264 !important;
    padding: 7px 15px;
    border-radius: 999px;
    font-size: 0.8rem;
    font-weight: 700;
    border: 1px solid #22c55e;
    box-shadow: 0 4px 14px rgba(0, 0, 0, 0.55);
    z-index: 9999;
    pointer-events: none;
}
.footer-kelompok1 {
    margin-top: 1.5rem;
    padding-top: 1rem;
    border-top: 1px solid #14532d;
    text-align: center;
    font-size: 0.85rem;
    color: #86efac !important;
}
.contact-wa-box {
    margin-top: 1.25rem;
    padding: 1.1rem 1.4rem;
    background-color: #0d2118;
    border: 1px solid #166534;
    border-radius: 12px;
    text-align: center;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.35);
}
.wa-btn {
    display: inline-block;
    margin-top: 0.55rem;
    background-color: #16a34a;
    color: #ffffff !important;
    text-decoration: none !important;
    font-weight: 700;
    font-size: 0.9rem;
    padding: 0.5rem 1.2rem;
    border-radius: 999px;
    border: 1px solid #4ade80;
    transition: background-color 0.2s ease;
}
.wa-btn:hover {
    background-color: #15803d;
}
</style>

<div class="hero-banner">
<div class="hero-badge">🌿 SK Walikota Semarang No. 556/407 • Pilot Project Desa Wisata Ramah Muslim 2026</div>
<h1 class="hero-title">Desa Wisata Kandri <span>(Dewi Kandri)</span></h1>
<div class="hero-tagline">“Kandri Ojo Nganti Sepi” — Ekowisata • Adventure • Edukasi Alam</div>
<p class="hero-desc">Destinasi ekowisata berbasis pemberdayaan masyarakat di Kelurahan Kandri, Kecamatan Gunungpati, Kota Semarang yang dikelola oleh <b>POKDARWIS Pandanaran</b>. Mengintegrasikan pelestarian alam Waduk Jatibarang, Legenda Gua Kreo, edukasi pertanian organik, dan tradisi budaya Jawa.</p>
</div>
""", unsafe_allow_html=True)

# 3. Data Bulanan Tahun 2025 (Data Resmi Slide 30 & 33 PPT)
df_kunjungan = pd.DataFrame([
    {'Bulan': 'Jan', 'Nama Bulan': 'Januari',   'Domestik': 810,  'Mancanegara': 14, 'Pendapatan': 92400000},
    {'Bulan': 'Feb', 'Nama Bulan': 'Februari',  'Domestik': 705,  'Mancanegara': 10, 'Pendapatan': 80100000},
    {'Bulan': 'Mar', 'Nama Bulan': 'Maret',     'Domestik': 755,  'Mancanegara': 12, 'Pendapatan': 85900000},
    {'Bulan': 'Apr', 'Nama Bulan': 'April',     'Domestik': 1545, 'Mancanegara': 27, 'Pendapatan': 176200000},
    {'Bulan': 'Mei', 'Nama Bulan': 'Mei',       'Domestik': 1180, 'Mancanegara': 19, 'Pendapatan': 134400000},
    {'Bulan': 'Jun', 'Nama Bulan': 'Juni',      'Domestik': 1070, 'Mancanegara': 16, 'Pendapatan': 121800000},
    {'Bulan': 'Jul', 'Nama Bulan': 'Juli',      'Domestik': 1235, 'Mancanegara': 21, 'Pendapatan': 140800000},
    {'Bulan': 'Agu', 'Nama Bulan': 'Agustus',   'Domestik': 940,  'Mancanegara': 15, 'Pendapatan': 107100000},
    {'Bulan': 'Sep', 'Nama Bulan': 'September', 'Domestik': 1135, 'Mancanegara': 20, 'Pendapatan': 129400000},
    {'Bulan': 'Okt', 'Nama Bulan': 'Oktober',   'Domestik': 890,  'Mancanegara': 14, 'Pendapatan': 101400000},
    {'Bulan': 'Nov', 'Nama Bulan': 'November',  'Domestik': 982,  'Mancanegara': 16, 'Pendapatan': 111820000},
    {'Bulan': 'Des', 'Nama Bulan': 'Desember',  'Domestik': 1500, 'Mancanegara': 26, 'Pendapatan': 171100000},
])
df_kunjungan['Total Pengunjung'] = df_kunjungan['Domestik'] + df_kunjungan['Mancanegara']

df_historis = pd.DataFrame([
    {'Tahun': '2021', 'Wisnus': 0,     'Wisman': 0,   'Pendapatan': 0,          'UMKM': 8,  'TK_Pria': 12, 'TK_Wanita': 8},
    {'Tahun': '2022', 'Wisnus': 6146,  'Wisman': 20,  'Pendapatan': 331050000,  'UMKM': 8,  'TK_Pria': 14, 'TK_Wanita': 8},
    {'Tahun': '2023', 'Wisnus': 10271, 'Wisman': 14,  'Pendapatan': 664525000,  'UMKM': 9,  'TK_Pria': 14, 'TK_Wanita': 9},
    {'Tahun': '2024', 'Wisnus': 15256, 'Wisman': 46,  'Pendapatan': 854532000,  'UMKM': 12, 'TK_Pria': 16, 'TK_Wanita': 9},
    {'Tahun': '2025', 'Wisnus': 12747, 'Wisman': 210, 'Pendapatan': 1452420000, 'UMKM': 14, 'TK_Pria': 16, 'TK_Wanita': 9},
])

df_paket = pd.DataFrame([
    {'Nama Paket': 'Tambahan / Tematik', 'Harga': 30000},
    {'Nama Paket': 'Paket Premium', 'Harga': 90000},
    {'Nama Paket': 'Paket Homestay (1 Malam)', 'Harga': 100000},
    {'Nama Paket': 'Paket Studi Banding', 'Harga': 110000},
    {'Nama Paket': 'Live In (2H 1M)', 'Harga': 300000},
    {'Nama Paket': 'Live In (3H 2M)', 'Harga': 450000},
    {'Nama Paket': 'Live In (4H 3M)', 'Harga': 600000},
])

df_alokasi = pd.DataFrame([
    {'Pos Anggaran': 'Operasional Kegiatan', 'Persentase': 60.0},
    {'Pos Anggaran': 'Marketing', 'Persentase': 12.5},
    {'Pos Anggaran': 'Pemandu Wisata', 'Persentase': 12.5},
    {'Pos Anggaran': 'Kas Pokdarwis', 'Persentase': 12.5},
    {'Pos Anggaran': 'Kas Wilayah', 'Persentase': 2.5},
])

# 4. Data Penjelasan Masing-Masing Wisata di Kandri
data_wisata = [
    {
        "kategori": "Wisata Alam & Adventure",
        "judul": "🏞️ Waduk Jatibarang & Gua Kreo",
        "deskripsi": "Ikon utama Desa Wisata Kandri berupa kawasan waduk asri yang dikelilingi perbukitan hijau serta pulau kecil tempat Gua Kreo berada. Wisatawan dapat menikmati panorama alam, interaksi dengan kawanan kera ekor panjang, serta spot foto jembatan ikonik di atas waduk.",
        "highlight": "Aktivitas: Wisata Perahu, Panorama Alam, & Wisata Sejarah Sunan Kalijaga"
    },
    {
        "kategori": "Wisata Alam & Adventure",
        "judul": "🚙 Offroad Jeep Adventure & Susur Sungai",
        "deskripsi": "Petualangan menyusuri jalur perbukitan, area persawahan, dan aliran sungai alami di sekitar Kelurahan Kandri menggunakan armada Jeep wisata (KSM Kantrasta) maupun jalur trekking air yang menyegarkan.",
        "highlight": "Cocok untuk: Wisatawan Petualang, Komunitas, & Gathering Perusahaan"
    },
    {
        "kategori": "Wisata Alam & Adventure",
        "judul": "🏕️ Outbond & Camping Ground",
        "deskripsi": "Area kegiatan luar ruang yang dirancang khusus untuk melatih kekompakan tim (team building) bagi pelajar maupun instansi. Tersedia wahana permainan ketangkasan anak hingga dewasa serta lahan perkemahan bernuansa pedesaan.",
        "highlight": "Fasilitas: Pemandu Outbond Profesional, Area Luas, & Paket Konsumsi"
    },
    {
        "kategori": "Wisata Budaya & Tradisi",
        "judul": "🐒 Tradisi Sesaji Rewanda & Sendratari Gua Kreo",
        "deskripsi": "Ritual budaya tahunan yang digelar setiap Minggu kedua bulan Syawal (Lebaran) sebagai wujud syukur masyarakat Kandri. Dimeriahkan arak-arakan gunungan hasil bumi untuk kawanan kera serta pementasan Sendratari Mahakarya Legenda Gua Kreo.",
        "highlight": "Jadwal Rutin: Minggu ke-2 Lebaran • Daya Tarik Wisatawan Tertinggi"
    },
    {
        "kategori": "Wisata Budaya & Tradisi",
        "judul": "🌾 Festival Obang-Abing & Tradisi Barikan",
        "deskripsi": "Festival Obang-Abing diselenggarakan setiap 24 September bertepatan dengan Hari Tani Nasional untuk mengapresiasi tradisi agraris warga. Selain itu, warga rutin menggelar Tradisi Barikan setiap malam 1 Muharam sebagai doa keselamatan desa.",
        "highlight": "Kesenian Pendukung: Kuda Lumping, Barongan, Karawitan Gamelan, & Rebana"
    },
    {
        "kategori": "Wisata Edukasi & Kriya",
        "judul": "🚜 Edukasi Pertanian & Peternakan Sapi Perah",
        "deskripsi": "Pengalaman belajar langsung di alam terbuka: mulai dari membajak sawah tradisional, menanam dan memanen padi, menanam ketela, menangkap ikan di kolam lumpur, hingga praktik memerah susu sapi perah dan membuat telur asin.",
        "highlight": "Target Peserta: Siswa PAUD/TK, SD, SMP/SMA, hingga Mahasiswa"
    },
    {
        "kategori": "Wisata Edukasi & Kriya",
        "judul": "🎨 Kriya Melukis Caping, Membatik & Gerabah",
        "deskripsi": "Pelatihan seni kerajinan tangan khas pedesaan yang dipandu langsung oleh pengrajin lokal Kandri. Setiap peserta dapat berkreasi melukis caping petani, membatik motif lokal, atau menghias gerabah untuk dibawa pulang sebagai kenang-kenangan.",
        "highlight": "Output: Karya Kriya Pribadi & Pelestarian Ekonomi Kreatif Warga"
    },
    {
        "kategori": "Kuliner & Akomodasi",
        "judul": "🍱 Kuliner Khas Sega Kethek, Gethuk & Homestay",
        "deskripsi": "Wisata gastronomi mencicipi kuliner legendaris Sega Kethek (nasi bungkus daun jati dengan lauk khas), Gethuk Ketek, aneka olahan singkong UMKM Mekarsari, serta pengalaman menginap bersama warga melalui program Live In / Homestay.",
        "highlight": "Dikelola oleh: Kelompok Kuliner, KWT, UMKM Mekarsari, & Paguyuban Homestay"
    }
]

# 5. Navigasi Utama Berbasis Tab
tab1, tab2 = st.tabs(["📊 Dashboard & Analisis 2025", "🌿 Jelajah Wisata & Budaya Kandri"])

# ==============================================================================
# TAB 1: DASHBOARD & ANALISIS 2025
# ==============================================================================
with tab1:
    with st.container(border=True):
        f_col1, f_col2 = st.columns([2.2, 1.3], gap="medium")
        with f_col1:
            kuartal = st.radio(
                "🌱 **Filter Data Ekowisata 2025 — Pilih Rentang Periode:**",
                ["Semua Bulan (Jan–Des 2025)", "Semester I (Jan–Jun)", "Semester II (Jul–Des)", "Pilih Bulan Manual"],
                horizontal=True
            )
        with f_col2:
            st.markdown(
                "<div style='font-size:0.84rem; color:#a7f3d0; padding-top:0.2rem;'>"
                "📍 <b>Lokasi:</b> Kel. Kandri, Kec. Gunungpati, Semarang<br>"
                "🏆 <b>Capaian 2025:</b> 14 UMKM Aktif & 25 Tenaga Kerja Lokal"
                "</div>",
                unsafe_allow_html=True
            )

        if kuartal == "Semua Bulan (Jan–Des 2025)":
            df_filt = df_kunjungan.copy()
        elif kuartal == "Semester I (Jan–Jun)":
            df_filt = df_kunjungan.iloc[0:6].copy()
        elif kuartal == "Semester II (Jul–Des)":
            df_filt = df_kunjungan.iloc[6:12].copy()
        else:
            bulan_pilih = st.multiselect(
                "Pilih Bulan Spesifik (2025):",
                options=df_kunjungan['Bulan'].tolist(),
                default=df_kunjungan['Bulan'].tolist()
            )
            df_filt = df_kunjungan[df_kunjungan['Bulan'].isin(bulan_pilih)]

    # Empat Kartu KPI Utama
    total_domestik = df_filt['Domestik'].sum()
    total_manca = df_filt['Mancanegara'].sum()
    total_pengunjung = df_filt['Total Pengunjung'].sum()
    total_pendapatan = df_filt['Pendapatan'].sum()
    rata_belanja = total_pendapatan / total_pengunjung if total_pengunjung > 0 else 0

    kpi_html = (
        '<div class="kpi-grid">'
        f'<div class="kpi-card"><div class="kpi-label">Total Kunjungan 2025</div><div class="kpi-value">{total_pengunjung:,} Orang</div><div class="kpi-sub">Wisnus: {total_domestik:,} • Wisman: {total_manca:,}</div></div>'
        f'<div class="kpi-card"><div class="kpi-label">Pendapatan Kotor 2025</div><div class="kpi-value">Rp{total_pendapatan/1e9:.2f} Miliar</div><div class="kpi-sub">Rp{total_pendapatan:,.0f} (+70% vs 2024)</div></div>'
        f'<div class="kpi-card"><div class="kpi-label">Rata-rata Belanja / Org</div><div class="kpi-value">Rp{rata_belanja:,.0f}</div><div class="kpi-sub">Wisman melonjak 4,5x lipat di 2025</div></div>'
        f'<div class="kpi-card"><div class="kpi-label">UMKM & Tenaga Kerja 2025</div><div class="kpi-value">14 UMKM • 25 TK</div><div class="kpi-sub">Tenaga Kerja: 16 Pria & 9 Wanita</div></div>'
        '</div>'
    )
    st.markdown(kpi_html, unsafe_allow_html=True)

    # Empat Grafik Utama (2x2) - Tema Dark Mode Menyatu
    bg_chart = '#0d2118'
    teks_chart = '#ecfdf5'
    hijau_emerald = '#10b981'
    hijau_limau = '#a3e635'
    hijau_toska = '#2dd4bf'
    emas_cerah = '#fbbf24'

    def style_dark_ax(ax, title_text, xlabel_text, ylabel_text):
        ax.set_facecolor(bg_chart)
        ax.set_title(title_text, pad=14, fontsize=11, fontweight='bold', color='#ffffff')
        ax.set_xlabel(xlabel_text, color='#a7f3d0', fontsize=9.5)
        ax.set_ylabel(ylabel_text, color='#a7f3d0', fontsize=9.5)
        ax.tick_params(colors='#d1fae5', labelsize=9)
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        ax.spines['left'].set_color('#166534')
        ax.spines['bottom'].set_color('#166534')

    col1, col2 = st.columns(2, gap="medium")

    with col1:
        fig1, ax1 = plt.subplots(figsize=(7, 4.4), facecolor=bg_chart)
        ax1.bar(df_filt['Bulan'], df_filt['Domestik'], color=hijau_emerald, label='Wisnus (Domestik)')
        ax1.bar(df_filt['Bulan'], df_filt['Mancanegara'], bottom=df_filt['Domestik'], color=emas_cerah, label='Wisman (Mancanegara)')
        style_dark_ax(ax1, "Distribusi Kunjungan Bulanan 2025 (Total 12.957 Orang)", "Bulan (2025)", "Pengunjung (Orang)")
        ax1.set_ylim(0, max(df_filt['Total Pengunjung'].max() * 1.25, 500) if len(df_filt) > 0 else 1900)
        leg1 = ax1.legend(frameon=False, loc='upper left')
        for text in leg1.get_texts():
            text.set_color(teks_chart)
        ax1.grid(axis='y', linestyle='--', alpha=0.25, color='#34d399')
        fig1.tight_layout()
        st.pyplot(fig1, use_container_width=True)

    with col2:
        fig2, ax2 = plt.subplots(figsize=(7, 4.4), facecolor=bg_chart)
        ax2.plot(df_filt['Bulan'], df_filt['Pendapatan'] / 1e6, marker='o', linewidth=2.5, markersize=7, color=hijau_limau)
        ax2.fill_between(df_filt['Bulan'], df_filt['Pendapatan'] / 1e6, color=hijau_emerald, alpha=0.22)
        style_dark_ax(ax2, "Tren Pendapatan Bulanan 2025 (Total Rp1,45 Miliar)", "Bulan (2025)", "Pendapatan (Juta Rp)")
        ax2.set_ylim(0, max((df_filt['Pendapatan'].max() / 1e6) * 1.25, 50) if len(df_filt) > 0 else 220)
        ax2.grid(True, linestyle='--', alpha=0.25, color='#34d399')
        fig2.tight_layout()
        st.pyplot(fig2, use_container_width=True)

    col3, col4 = st.columns(2, gap="medium")

    with col3:
        fig3, ax3 = plt.subplots(figsize=(7, 4.4), facecolor=bg_chart)
        x_idx = range(len(df_historis))
        w_bar = 0.35
        b1 = ax3.bar([i - w_bar/2 for i in x_idx], df_historis['UMKM'], width=w_bar, color=hijau_toska, label='Jumlah UMKM')
        b2 = ax3.bar([i + w_bar/2 for i in x_idx], df_historis['TK_Pria'] + df_historis['TK_Wanita'], width=w_bar, color=hijau_limau, label='Total Tenaga Kerja')
        for bar in b1:
            h = bar.get_height()
            ax3.text(bar.get_x() + bar.get_width()/2, h + 0.5, f"{int(h)}", ha='center', fontsize=8.5, fontweight='bold', color=hijau_toska)
        for bar in b2:
            h = bar.get_height()
            ax3.text(bar.get_x() + bar.get_width()/2, h + 0.5, f"{int(h)}", ha='center', fontsize=8.5, fontweight='bold', color=hijau_limau)
        ax3.set_xticks(list(x_idx))
        ax3.set_xticklabels(df_historis['Tahun'])
        ax3.set_ylim(0, 30)
        style_dark_ax(ax3, "Pertumbuhan UMKM (14 Unit) & Tenaga Kerja (25 Org) s.d. 2025", "Tahun", "Jumlah (Unit / Orang)")
        leg3 = ax3.legend(frameon=False, loc='upper left')
        for text in leg3.get_texts():
            text.set_color(teks_chart)
        ax3.grid(axis='y', linestyle='--', alpha=0.25, color='#34d399')
        fig3.tight_layout()
        st.pyplot(fig3, use_container_width=True)

    with col4:
        fig4, ax4 = plt.subplots(figsize=(7, 4.4), facecolor=bg_chart)
        a_sort = df_alokasi.sort_values('Persentase')
        warna_alokasi = [emas_cerah, hijau_toska, hijau_toska, hijau_toska, hijau_limau]
        bars4 = ax4.barh(a_sort['Pos Anggaran'], a_sort['Persentase'], color=warna_alokasi, height=0.6)
        for bar in bars4:
            w = bar.get_width()
            ax4.text(w + 1.5, bar.get_y() + bar.get_height()/2, f"{w:.1f}%", va='center', fontsize=9, color='#ffffff', fontweight='bold')
        ax4.set_xlim(0, 76)
        style_dark_ax(ax4, "60% Pendapatan Dialokasikan untuk Operasional", "Persentase Bagi Hasil (%)", "")
        ax4.grid(axis='x', linestyle='--', alpha=0.25, color='#34d399')
        fig4.tight_layout()
        st.pyplot(fig4, use_container_width=True)

    # Tabel Rekapitulasi Bulanan + Baris Total Tahun 2025
    st.divider()
    st.subheader("📋 Rekapitulasi Kunjungan & Pendapatan Bulanan (Tahun 2025)")

    df_tabel = df_filt[['Nama Bulan', 'Domestik', 'Mancanegara', 'Total Pengunjung', 'Pendapatan']].copy()
    baris_total = pd.DataFrame([{
        'Nama Bulan': 'TOTAL TAHUN 2025 (RESMI)',
        'Domestik': df_tabel['Domestik'].sum(),
        'Mancanegara': df_tabel['Mancanegara'].sum(),
        'Total Pengunjung': df_tabel['Total Pengunjung'].sum(),
        'Pendapatan': df_tabel['Pendapatan'].sum(),
    }])
    df_tabel_lengkap = pd.concat([df_tabel, baris_total], ignore_index=True)

    df_tabel_lengkap['Domestik'] = df_tabel_lengkap['Domestik'].map('{:,}'.format)
    df_tabel_lengkap['Mancanegara'] = df_tabel_lengkap['Mancanegara'].map('{:,}'.format)
    df_tabel_lengkap['Total Pengunjung'] = df_tabel_lengkap['Total Pengunjung'].map('{:,}'.format)
    df_tabel_lengkap['Pendapatan'] = df_tabel_lengkap['Pendapatan'].map('Rp{:,.0f}'.format)

    st.dataframe(df_tabel_lengkap, use_container_width=True, hide_index=True)

    # Kalkulator Simulasi Paket Rombongan
    st.divider()
    st.subheader("🧮 Simulasi Biaya Paket Rombongan & Bagi Hasil Pokdarwis")
    s1, s2 = st.columns(2, gap="medium")
    paket_dipilih = s1.selectbox("Pilih Paket Ekowisata:", df_paket['Nama Paket'])
    jumlah_orang = s2.number_input("Jumlah Peserta (Orang):", min_value=1, value=30)

    harga_satuan = df_paket.loc[df_paket['Nama Paket'] == paket_dipilih, 'Harga'].values[0]
    total_biaya = harga_satuan * jumlah_orang

    sim_html = (
        '<div class="sim-grid">'
        f'<div class="sim-card"><div class="sim-label">Total Biaya Paket</div><div class="sim-value">Rp{total_biaya:,}</div></div>'
        f'<div class="sim-card"><div class="sim-label">Operasional Kegiatan (60%)</div><div class="sim-value">Rp{int(total_biaya*0.6):,}</div></div>'
        f'<div class="sim-card"><div class="sim-label">Kas Pokdarwis (12,5%)</div><div class="sim-value">Rp{int(total_biaya*0.125):,}</div></div>'
        f'<div class="sim-card"><div class="sim-label">Pemandu & Marketing (25%)</div><div class="sim-value">Rp{int(total_biaya*0.25):,}</div></div>'
        '</div>'
    )
    st.markdown(sim_html, unsafe_allow_html=True)

# ==============================================================================
# TAB 2: JELAJAH WISATA & BUDAYA KANDRI
# ==============================================================================
with tab2:
    st.subheader("🌿 Ragam Daya Tarik Wisata Desa Wisata Kandri")
    st.write(
        "Desa Wisata Kandri menawarkan perpaduan wisata alam, petualangan luar ruang, pelestarian tradisi Jawa, "
        "edukasi pertanian organik, serta kuliner khas pedesaan."
    )

    with st.container(border=True):
        kategori_pilihan = st.radio(
            "🔍 **Filter Kategori Daya Tarik:**",
            ["Semua Kategori", "Wisata Alam & Adventure", "Wisata Budaya & Tradisi", "Wisata Edukasi & Kriya", "Kuliner & Akomodasi"],
            horizontal=True
        )

    if kategori_pilihan == "Semua Kategori":
        wisata_tampil = data_wisata
    else:
        wisata_tampil = [w for w in data_wisata if w["kategori"] == kategori_pilihan]

    cards_list = ['<div class="wisata-grid">']
    for w in wisata_tampil:
        cards_list.append(
            f'<div class="wisata-card">'
            f'<div>'
            f'<div class="wisata-cat">{w["kategori"]}</div>'
            f'<div class="wisata-title">{w["judul"]}</div>'
            f'<div class="wisata-desc">{w["deskripsi"]}</div>'
            f'</div>'
            f'<div class="wisata-highlight">{w["highlight"]}</div>'
            f'</div>'
        )
    cards_list.append('</div>')
    st.markdown("".join(cards_list), unsafe_allow_html=True)

    st.divider()
    st.subheader("🎟️ Daftar Tarif Paket Kunjungan Wisata")
    df_paket_tampil = df_paket.copy()
    df_paket_tampil['Tarif per Pack'] = df_paket_tampil['Harga'].map('Rp{:,.0f}'.format)
    st.dataframe(df_paket_tampil[['Nama Paket', 'Tarif per Pack']], use_container_width=True, hide_index=True)

st.caption("Sumber Data: Profil Desa Wisata Kandri 2026 (Slide 30–33: Kunjungan Wisata, Tenaga Kerja, UMKM, & Pendapatan Kotor 2021–2025).")

# ==============================================================================
# CONTACT ME WHATSAPP & WATERMARK DEVELOPED BY KELOMPOK 1
# ==============================================================================
st.markdown("""
<div class="contact-wa-box">
    <div style="font-size: 0.95rem; font-weight: 700; color: #ecfdf5;">
        📞 Butuh Informasi Lebih Lanjut atau Reservasi Paket Wisata?
    </div>
    <div style="font-size: 0.85rem; color: #a7f3d0; margin-top: 0.2rem;">
        Contact Person: <b>Nathanael Kevin</b> (+62 882-2757-6849)
    </div>
    <a class="wa-btn" href="https://wa.me/6288227576849?text=Halo%20Nathanael%20Kevin,%20saya%20ingin%20bertanya%20mengenai%20Desa%20Wisata%20Kandri." target="_blank">
        💬 Hubungi via WhatsApp
    </a>
</div>

<div class="watermark-floating">
    🌿 Developed by Kelompok 1
</div>

<div class="footer-kelompok1">
    Developed by <b style="color: #bef264;">Kelompok 1</b> • Dashboard Ekowisata Desa Wisata Kandri 2025
</div>
""", unsafe_allow_html=True)
