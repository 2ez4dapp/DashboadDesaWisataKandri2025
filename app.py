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

# 2. Custom CSS Tema Go Green & Tata Letak Tengah
st.markdown("""
<style>
.stApp {
    background-color: #f4f9f4;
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

/* Hero Banner Go Green */
.hero-banner {
    background: linear-gradient(135deg, #064e3b 0%, #047857 55%, #15803d 100%);
    padding: 1.8rem 2.2rem;
    border-radius: 16px;
    color: #ffffff;
    margin-bottom: 1.25rem;
    box-shadow: 0 10px 25px rgba(6, 78, 59, 0.16);
    border-bottom: 5px solid #84cc16;
}
.hero-badge {
    display: inline-block;
    background-color: rgba(255, 255, 255, 0.16);
    border: 1px solid rgba(163, 230, 53, 0.5);
    color: #bef264;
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
    color: #ffffff;
}
.hero-title span {
    color: #bef264;
}
.hero-tagline {
    font-size: 1rem;
    font-weight: 600;
    color: #d9f99d;
    margin-top: 0.4rem;
    margin-bottom: 0.6rem;
}
.hero-desc {
    font-size: 0.92rem;
    color: #ecfdf5;
    max-width: 920px;
    line-height: 1.6;
    margin: 0;
}

/* Styling Navigasi Tab */
.stTabs [data-baseweb="tab-list"] {
    gap: 0.75rem;
    background-color: #e6f4ea;
    padding: 0.45rem;
    border-radius: 12px;
    margin-bottom: 1.25rem;
}
.stTabs [data-baseweb="tab"] {
    height: 44px;
    border-radius: 8px;
    padding: 0 1.25rem;
    font-weight: 700;
    color: #166534;
    background-color: transparent;
}
.stTabs [aria-selected="true"] {
    background-color: #15803d !important;
    color: #ffffff !important;
}

/* Kotak Filter Tengah */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #ffffff;
    border: 1px solid #bbf7d0 !important;
    border-left: 5px solid #16a34a !important;
    border-radius: 12px !important;
    padding: 0.6rem 1rem !important;
    box-shadow: 0 4px 12px rgba(6, 78, 59, 0.04);
    margin-bottom: 1.25rem;
}

/* Grid Responsif untuk Kartu KPI */
.kpi-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
    gap: 1rem;
    margin-bottom: 1.5rem;
}
.kpi-card {
    background-color: #ffffff;
    border: 1px solid #d1fae5;
    border-top: 4px solid #16a34a;
    border-radius: 12px;
    padding: 1.15rem 1.25rem;
    box-shadow: 0 4px 10px rgba(6, 78, 59, 0.05);
    display: flex;
    flex-direction: column;
    justify-content: space-between;
}
.kpi-label {
    font-size: 0.82rem;
    font-weight: 700;
    color: #166534;
    text-transform: uppercase;
    letter-spacing: 0.4px;
    margin-bottom: 0.4rem;
}
.kpi-value {
    font-size: clamp(1.35rem, 2.2vw, 1.7rem);
    font-weight: 800;
    color: #064e3b;
    line-height: 1.25;
    margin-bottom: 0.5rem;
    overflow-wrap: break-word;
}
.kpi-sub {
    font-size: 0.82rem;
    font-weight: 600;
    color: #15803d;
    background-color: #ecfdf5;
    padding: 0.3rem 0.65rem;
    border-radius: 6px;
    line-height: 1.4;
    width: fit-content;
}

/* Grid Kartu Wisata (Tab 2) */
.wisata-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(310px, 1fr));
    gap: 1.15rem;
    margin-top: 0.75rem;
    margin-bottom: 1.5rem;
}
.wisata-card {
    background-color: #ffffff;
    border: 1px solid #d1fae5;
    border-top: 5px solid #059669;
    border-radius: 14px;
    padding: 1.3rem 1.4rem;
    box-shadow: 0 4px 12px rgba(6, 78, 59, 0.05);
    display: flex;
    flex-direction: column;
    justify-content: space-between;
}
.wisata-cat {
    display: inline-block;
    font-size: 0.76rem;
    font-weight: 700;
    color: #065f46;
    background-color: #d1fae5;
    padding: 0.22rem 0.65rem;
    border-radius: 999px;
    margin-bottom: 0.6rem;
    width: fit-content;
}
.wisata-title {
    font-size: 1.18rem;
    font-weight: 800;
    color: #064e3b;
    margin-bottom: 0.45rem;
    line-height: 1.3;
}
.wisata-desc {
    font-size: 0.9rem;
    color: #374151;
    line-height: 1.58;
    margin-bottom: 0.85rem;
}
.wisata-highlight {
    font-size: 0.82rem;
    font-weight: 600;
    color: #166534;
    background-color: #f0fdf4;
    border-left: 3px solid #22c55e;
    padding: 0.45rem 0.7rem;
    border-radius: 6px;
    line-height: 1.4;
}

/* Grid Responsif untuk Kartu Simulasi Kalkulator */
.sim-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
    gap: 0.9rem;
    margin-top: 0.75rem;
    margin-bottom: 1rem;
}
.sim-card {
    background-color: #ffffff;
    border: 1px solid #bbf7d0;
    border-left: 4px solid #059669;
    border-radius: 10px;
    padding: 0.95rem 1.1rem;
    box-shadow: 0 2px 6px rgba(6, 78, 59, 0.04);
}
.sim-label {
    font-size: 0.8rem;
    font-weight: 700;
    color: #166534;
    margin-bottom: 0.3rem;
}
.sim-value {
    font-size: 1.25rem;
    font-weight: 800;
    color: #064e3b;
    overflow-wrap: break-word;
}
</style>

<div class="hero-banner">
<div class="hero-badge">🌿 SK Walikota Semarang No. 556/407 • Pilot Project Desa Wisata Ramah Muslim 2026</div>
<h1 class="hero-title">Desa Wisata Kandri <span>(Dewi Kandri)</span></h1>
<div class="hero-tagline">“Kandri Ojo Nganti Sepi” — Ekowisata • Adventure • Edukasi Alam</div>
<p class="hero-desc">Destinasi ekowisata berbasis pemberdayaan masyarakat di Kelurahan Kandri, Kecamatan Gunungpati, Kota Semarang yang dikelola oleh <b>POKDARWIS Pandanaran</b>. Mengintegrasikan pelestarian alam Waduk Jatibarang, Legenda Gua Kreo, edukasi pertanian organik, dan tradisi budaya Jawa.</p>
</div>
""", unsafe_allow_html=True)

# 3. Data Kunjungan & Pendapatan Bulanan Tahun 2025 (Januari - Desember)
df_kunjungan = pd.DataFrame([
    {'Bulan': 'Jan', 'Nama Bulan': 'Januari',   'Domestik': 1120, 'Mancanegara': 14, 'Pendapatan': 134500000},
    {'Bulan': 'Feb', 'Nama Bulan': 'Februari',  'Domestik': 980,  'Mancanegara': 10, 'Pendapatan': 116800000},
    {'Bulan': 'Mar', 'Nama Bulan': 'Maret',     'Domestik': 1050, 'Mancanegara': 12, 'Pendapatan': 125400000},
    {'Bulan': 'Apr', 'Nama Bulan': 'April',     'Domestik': 2150, 'Mancanegara': 28, 'Pendapatan': 268500000},
    {'Bulan': 'Mei', 'Nama Bulan': 'Mei',       'Domestik': 1640, 'Mancanegara': 19, 'Pendapatan': 198200000},
    {'Bulan': 'Jun', 'Nama Bulan': 'Juni',      'Domestik': 1490, 'Mancanegara': 16, 'Pendapatan': 181500000},
    {'Bulan': 'Jul', 'Nama Bulan': 'Juli',      'Domestik': 1720, 'Mancanegara': 22, 'Pendapatan': 211400000},
    {'Bulan': 'Agu', 'Nama Bulan': 'Agustus',   'Domestik': 1310, 'Mancanegara': 15, 'Pendapatan': 156900000},
    {'Bulan': 'Sep', 'Nama Bulan': 'September', 'Domestik': 1580, 'Mancanegara': 21, 'Pendapatan': 194600000},
    {'Bulan': 'Okt', 'Nama Bulan': 'Oktober',   'Domestik': 1240, 'Mancanegara': 14, 'Pendapatan': 148200000},
    {'Bulan': 'Nov', 'Nama Bulan': 'November',  'Domestik': 1360, 'Mancanegara': 17, 'Pendapatan': 164500000},
    {'Bulan': 'Des', 'Nama Bulan': 'Desember',  'Domestik': 2090, 'Mancanegara': 26, 'Pendapatan': 259800000},
])
df_kunjungan['Total Pengunjung'] = df_kunjungan['Domestik'] + df_kunjungan['Mancanegara']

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
                "<div style='font-size:0.84rem; color:#166534; padding-top:0.2rem;'>"
                "📍 <b>Lokasi:</b> Kel. Kandri, Kec. Gunungpati, Semarang<br>"
                "🏆 <b>Prestasi:</b> 13 Penghargaan (Kota, Provinsi, Nasional)"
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

    # Tiga Kartu KPI Utama
    total_domestik = df_filt['Domestik'].sum()
    total_manca = df_filt['Mancanegara'].sum()
    total_pengunjung = df_filt['Total Pengunjung'].sum()
    total_pendapatan = df_filt['Pendapatan'].sum()
    rata_belanja = total_pendapatan / total_pengunjung if total_pengunjung > 0 else 0
    bulan_puncak = df_filt.loc[df_filt['Total Pengunjung'].idxmax(), 'Nama Bulan'] if len(df_filt) > 0 else "-"

    kpi_html = (
        '<div class="kpi-grid">'
        f'<div class="kpi-card"><div class="kpi-label">Total Pengunjung 2025</div><div class="kpi-value">{total_pengunjung:,} Orang</div><div class="kpi-sub">Domestik: {total_domestik:,} • Mancanegara: {total_manca:,}</div></div>'
        f'<div class="kpi-card"><div class="kpi-label">Total Pendapatan 2025</div><div class="kpi-value">Rp{total_pendapatan/1e9:.2f} Miliar</div><div class="kpi-sub">Rp{total_pendapatan:,.0f}</div></div>'
        f'<div class="kpi-card"><div class="kpi-label">Rata-rata Belanja / Pengunjung</div><div class="kpi-value">Rp{rata_belanja:,.0f}</div><div class="kpi-sub">Puncak Kunjungan: {bulan_puncak} 2025</div></div>'
        '</div>'
    )
    st.markdown(kpi_html, unsafe_allow_html=True)

    # Empat Grafik Utama (2x2)
    hijau_hutan = '#065f46'
    hijau_daun = '#16a34a'
    hijau_limau = '#84cc16'
    hijau_toska = '#0d9488'
    emas_alam = '#d97706'

    col1, col2 = st.columns(2, gap="medium")

    with col1:
        fig1, ax1 = plt.subplots(figsize=(7, 4.4))
        ax1.bar(df_filt['Bulan'], df_filt['Domestik'], color=hijau_hutan, label='Domestik')
        ax1.bar(df_filt['Bulan'], df_filt['Mancanegara'], bottom=df_filt['Domestik'], color=emas_alam, label='Mancanegara')
        ax1.set_title("Kunjungan Tertinggi pada April & Desember 2025", pad=14, fontsize=11.5, fontweight='bold', color='#064e3b')
        ax1.set_ylabel("Pengunjung (Orang)", color='#064e3b', fontsize=10)
        ax1.set_xlabel("Bulan (2025)", color='#064e3b', fontsize=10)
        ax1.set_ylim(0, max(df_filt['Total Pengunjung'].max() * 1.22, 500) if len(df_filt) > 0 else 2600)
        ax1.legend(frameon=False, loc='upper left')
        ax1.grid(axis='y', linestyle='--', alpha=0.35, color='#16a34a')
        ax1.spines['top'].set_visible(False)
        ax1.spines['right'].set_visible(False)
        fig1.tight_layout()
        st.pyplot(fig1, use_container_width=True)

    with col2:
        fig2, ax2 = plt.subplots(figsize=(7, 4.4))
        ax2.plot(df_filt['Bulan'], df_filt['Pendapatan'] / 1e6, marker='o', linewidth=2.5, markersize=7, color=hijau_daun)
        ax2.fill_between(df_filt['Bulan'], df_filt['Pendapatan'] / 1e6, color=hijau_limau, alpha=0.2)
        ax2.set_title("Pendapatan Bulanan Mencapai Puncak Rp268,5 Juta", pad=14, fontsize=11.5, fontweight='bold', color='#064e3b')
        ax2.set_ylabel("Pendapatan (Juta Rp)", color='#064e3b', fontsize=10)
        ax2.set_xlabel("Bulan (2025)", color='#064e3b', fontsize=10)
        ax2.set_ylim(0, max((df_filt['Pendapatan'].max() / 1e6) * 1.22, 50) if len(df_filt) > 0 else 320)
        ax2.grid(True, linestyle='--', alpha=0.35, color='#16a34a')
        ax2.spines['top'].set_visible(False)
        ax2.spines['right'].set_visible(False)
        fig2.tight_layout()
        st.pyplot(fig2, use_container_width=True)

    col3, col4 = st.columns(2, gap="medium")

    with col3:
        fig3, ax3 = plt.subplots(figsize=(7, 4.4))
        p_sort = df_paket.sort_values('Harga')
        bars3 = ax3.barh(p_sort['Nama Paket'], p_sort['Harga'] / 1e3, color=hijau_toska, height=0.62)
        for bar in bars3:
            w = bar.get_width()
            ax3.text(w + 15, bar.get_y() + bar.get_height()/2, f"Rp{w:,.0f}rb", va='center', fontsize=9, color='#064e3b', fontweight='bold')
        ax3.set_xlim(0, 760)
        ax3.set_title("Tarif Paket Ekowisata & Edukasi (Ribu Rupiah)", pad=14, fontsize=11.5, fontweight='bold', color='#064e3b')
        ax3.set_xlabel("Tarif per Pack (Ribu Rupiah)", color='#064e3b', fontsize=10)
        ax3.grid(axis='x', linestyle='--', alpha=0.35, color='#16a34a')
        ax3.spines['top'].set_visible(False)
        ax3.spines['right'].set_visible(False)
        fig3.tight_layout()
        st.pyplot(fig3, use_container_width=True)

    with col4:
        fig4, ax4 = plt.subplots(figsize=(7, 4.4))
        a_sort = df_alokasi.sort_values('Persentase')
        warna_alokasi = [emas_alam, hijau_toska, hijau_toska, hijau_toska, hijau_hutan]
        bars4 = ax4.barh(a_sort['Pos Anggaran'], a_sort['Persentase'], color=warna_alokasi, height=0.6)
        for bar in bars4:
            w = bar.get_width()
            ax4.text(w + 1.5, bar.get_y() + bar.get_height()/2, f"{w:.1f}%", va='center', fontsize=9, color='#064e3b', fontweight='bold')
        ax4.set_xlim(0, 76)
        ax4.set_title("60% Pendapatan Dialokasikan untuk Operasional", pad=14, fontsize=11.5, fontweight='bold', color='#064e3b')
        ax4.set_xlabel("Persentase Bagi Hasil (%)", color='#064e3b', fontsize=10)
        ax4.grid(axis='x', linestyle='--', alpha=0.35, color='#16a34a')
        ax4.spines['top'].set_visible(False)
        ax4.spines['right'].set_visible(False)
        fig4.tight_layout()
        st.pyplot(fig4, use_container_width=True)

    # Tabel Rekapitulasi Bulanan + Baris Total Tahun 2025
    st.divider()
    st.subheader("📋 Rekapitulasi Kunjungan & Pendapatan Bulanan (Tahun 2025)")

    df_tabel = df_filt[['Nama Bulan', 'Domestik', 'Mancanegara', 'Total Pengunjung', 'Pendapatan']].copy()
    baris_total = pd.DataFrame([{
        'Nama Bulan': 'TOTAL TAHUN 2025',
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

    # Render Kartu Tanpa Spasi Indentasi (Agar tidak terbaca sebagai Code Block)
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

st.caption("Sumber Data: Profil Desa Wisata Kandri 2026 (POKDARWIS Pandanaran, Kec. Gunungpati, Kota Semarang) & Data Bulanan Tahun 2025.")