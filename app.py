import streamlit as st
from pdf_processor import ekstrak_pdf, potong_teks, cari_konteks_relevan
from ai_engine import ringkas_dokumen, jawab_pertanyaan

st.set_page_config(
    page_title="BacaIn — Asisten AI Materi Kuliah",
    page_icon="📘",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Inisialisasi Session State
if "messages" not in st.session_state:
    st.session_state.messages = []
if "ringkasan" not in st.session_state:
    st.session_state.ringkasan = ""
if "chunks" not in st.session_state:
    st.session_state.chunks = []
if "info_dokumen" not in st.session_state:
    st.session_state.info_dokumen = None
if "pending_prompt" not in st.session_state:
    st.session_state.pending_prompt = None
if "tema" not in st.session_state:
    st.session_state.tema = "⬛ Hitam"

# Sidebar Upload & Pengaturan Tema
with st.sidebar:
    st.markdown("### 🌓 Tampilan & Suasana")
    st.session_state.tema = st.radio(
        "Pilih Mode Warna",
        ["⬛ Hitam", "⬜ Putih"],
        horizontal=True,
        label_visibility="collapsed"
    )
    hujan_salju = st.toggle("❄️ Efek Hujan Salju", value=True)

    st.divider()
    st.markdown("### 📂 Panel Dokumen")
    st.caption("Upload slide atau modul PDF mata kuliah buat diringkas otomatis.")
    uploaded_file = st.file_uploader("Pilih file PDF", type=["pdf"], label_visibility="collapsed")

    if uploaded_file is not None:
        if st.button("✨ Proses & Ringkas PDF", type="primary", use_container_width=True):
            with st.spinner("Lagi ngebaca halaman & nyusun poin penting..."):
                data_halaman = ekstrak_pdf(uploaded_file)
                if not data_halaman:
                    st.error("Teks gagal dibaca. Pastiin PDF-nya bukan hasil scan gambar.")
                else:
                    chunks = potong_teks(data_halaman)
                    st.session_state.chunks = chunks
                    st.session_state.ringkasan = ringkas_dokumen(data_halaman)
                    st.session_state.info_dokumen = {
                        "nama": uploaded_file.name,
                        "halaman": len(data_halaman),
                        "chunks": len(chunks)
                    }
                    st.session_state.messages = []
                    st.rerun()

    if st.session_state.info_dokumen:
        st.divider()
        if st.button("🗑️ Bersihin Riwayat Chat", use_container_width=True):
            st.session_state.messages = []
            st.rerun()

    st.divider()
    st.caption("**BacaIn v1.2** • Asisten Belajar Mahasiswa\nJawaban dikunci ketat sesuai isi dokumen.")

# Palet Warna Dinamis
is_putih = st.session_state.tema == "⬜ Putih"

if is_putih:
    bg_utama = "#F1F5F9"
    bg_sidebar = "#E2E8F0"
    bg_kartu = "#FFFFFF"
    border_warna = "#CBD5E1"
    teks_utama = "#0F172A"
    teks_sekunder = "#475569"
    btn_primary_bg = "#0F172A"
    btn_primary_teks = "#FFFFFF"
    btn_sec_bg = "#FFFFFF"
    btn_sec_teks = "#0F172A"
    badge_bg = "#0F172A"
    badge_teks = "#FFFFFF"
    code_bg = "#E2E8F0"
    snow_color = "#64748B"
else:
    bg_utama = "#0B0B0D"
    bg_sidebar = "#121215"
    bg_kartu = "#17171B"
    border_warna = "#2D2D35"
    teks_utama = "#F8FAFC"
    teks_sekunder = "#A1A1AA"
    btn_primary_bg = "#FFFFFF"
    btn_primary_teks = "#0B0B0D"
    btn_sec_bg = "#1E1E24"
    btn_sec_teks = "#F8FAFC"
    badge_bg = "#FFFFFF"
    badge_teks = "#0B0B0D"
    code_bg = "#27272A"
    snow_color = "#FFFFFF"

# CSS Animasi Hujan Salju
css_salju = ""
if hujan_salju:
    css_salju = f"""
@keyframes saljuTurun {{
    0% {{ transform: translateY(-10vh) translateX(0px) rotate(0deg); opacity: 0; }}
    15% {{ opacity: 0.85; }}
    85% {{ opacity: 0.85; }}
    100% {{ transform: translateY(105vh) translateX(22px) rotate(360deg); opacity: 0; }}
}}
.snow-overlay {{
    position: fixed;
    inset: 0;
    pointer-events: none;
    z-index: 9999;
    overflow: hidden;
}}
.flake {{
    position: absolute;
    top: -5%;
    color: {snow_color};
    user-select: none;
    animation-name: saljuTurun;
    animation-timing-function: linear;
    animation-iteration-count: infinite;
}}
"""

# Terapkan CSS Utama
st.markdown(f"""
<style>
.stAppDeployButton, [data-testid="stDeployButton"], #MainMenu, footer {{
    display: none !important;
}}
[data-testid="stHeader"] {{
    background: transparent !important;
}}
.stApp, [data-testid="stAppViewContainer"] {{
    background-color: {bg_utama} !important;
    color: {teks_utama} !important;
}}
[data-testid="stSidebar"], [data-testid="stSidebar"] > div:first-child {{
    background-color: {bg_sidebar} !important;
    border-right: 1px solid {border_warna} !important;
}}
.stApp h1, .stApp h2, .stApp h3, .stApp h4,
.stApp p, .stApp li, .stApp label, .stApp span,
[data-testid="stMarkdownContainer"] {{
    color: {teks_utama} !important;
}}
[data-testid="stCaptionContainer"] p {{
    color: {teks_sekunder} !important;
}}
code {{
    background-color: {code_bg} !important;
    color: {teks_utama} !important;
    border: 1px solid {border_warna} !important;
}}
.hero-card {{
    background-color: {bg_kartu};
    border: 1px solid {border_warna};
    border-left: 6px solid {teks_utama};
    border-radius: 14px;
    padding: 1.4rem 1.8rem;
    margin-bottom: 1.2rem;
}}
.hero-badge {{
    display: inline-block;
    background-color: {badge_bg};
    color: {badge_teks} !important;
    font-size: 0.72rem;
    font-weight: 700;
    padding: 4px 12px;
    border-radius: 999px;
    margin-bottom: 0.55rem;
    letter-spacing: 0.5px;
}}
.hero-title {{
    font-size: 2rem;
    font-weight: 800;
    color: {teks_utama} !important;
    margin: 0;
    line-height: 1.2;
}}
.hero-subtitle {{
    color: {teks_sekunder} !important;
    font-size: 0.95rem;
    margin-top: 0.4rem;
    margin-bottom: 0;
}}
[data-testid="stMetric"],
[data-testid="stVerticalBlockBorderWrapper"] {{
    background-color: {bg_kartu} !important;
    border: 1px solid {border_warna} !important;
    border-radius: 12px !important;
}}
[data-testid="stMetric"] {{
    padding: 14px 18px !important;
}}
[data-testid="stMetricLabel"] p {{
    color: {teks_sekunder} !important;
}}
[data-testid="stMetricValue"] div {{
    color: {teks_utama} !important;
}}
button[kind="primary"], [data-testid="stBaseButton-primary"] {{
    background-color: {btn_primary_bg} !important;
    color: {btn_primary_teks} !important;
    border: 1px solid {btn_primary_bg} !important;
    font-weight: 700 !important;
}}
button[kind="primary"] p, [data-testid="stBaseButton-primary"] p {{
    color: {btn_primary_teks} !important;
}}
button[kind="secondary"], [data-testid="stBaseButton-secondary"],
[data-testid="stDownloadButton"] button {{
    background-color: {btn_sec_bg} !important;
    color: {btn_sec_teks} !important;
    border: 1px solid {border_warna} !important;
}}
button[kind="secondary"] p, [data-testid="stBaseButton-secondary"] p,
[data-testid="stDownloadButton"] button p {{
    color: {btn_sec_teks} !important;
}}
[data-testid="stFileUploader"] section {{
    background-color: {bg_kartu} !important;
    border: 1px dashed {border_warna} !important;
}}
[data-testid="stBottom"], [data-testid="stBottom"] > div {{
    background-color: {bg_utama} !important;
}}
[data-testid="stChatInput"] {{
    background-color: {bg_kartu} !important;
    border: 1px solid {border_warna} !important;
}}
[data-testid="stChatInput"] textarea {{
    color: {teks_utama} !important;
}}
[data-testid="stChatMessage"] {{
    background-color: {bg_kartu} !important;
    border: 1px solid {border_warna} !important;
    border-radius: 12px !important;
}}
{css_salju}
</style>
""", unsafe_allow_html=True)

# Render Butiran Salju Turun
if hujan_salju:
    flakes_data = [
        ("❄", "5%", "9s", "0s", "13px"),
        ("•", "14%", "7s", "1.5s", "15px"),
        ("❅", "24%", "11s", "0.5s", "12px"),
        ("•", "35%", "8s", "3s", "14px"),
        ("❄", "47%", "10s", "2s", "14px"),
        ("•", "58%", "7.5s", "0.8s", "16px"),
        ("❅", "69%", "12s", "2.5s", "12px"),
        ("•", "79%", "8.5s", "1.2s", "14px"),
        ("❄", "89%", "9.5s", "3.5s", "13px"),
        ("•", "95%", "7.8s", "0.3s", "15px"),
    ]
    flakes_html = "".join(
        f"<span class='flake' style='left:{x}; animation-duration:{dur}; animation-delay:{delay}; font-size:{size};'>{char}</span>"
        for char, x, dur, delay, size in flakes_data
    )
    st.markdown(f"<div class='snow-overlay'>{flakes_html}</div>", unsafe_allow_html=True)

# Hero Header
st.markdown(
    '<div class="hero-card">'
    '<div class="hero-badge">AI STUDY ASSISTANT • GEMINI 3.5 FLASH LITE</div>'
    '<h1 class="hero-title">📘 BacaIn</h1>'
    '<p class="hero-subtitle">Ubah materi kuliah PDF yang tebal jadi ringkasan terstruktur dan tanya jawab akurat lengkap sama nomor halamannya.</p>'
    '</div>',
    unsafe_allow_html=True
)

# Tampilan Awal Sebelum PDF Di-upload
if not st.session_state.info_dokumen:
    st.markdown("#### Cara Kerja Singkat")
    col1, col2, col3 = st.columns(3)
    with col1:
        with st.container(border=True):
            st.markdown("**1. Upload Materi PDF**")
            st.caption("Pilih modul atau slide perkuliahan berformat PDF lewat panel di sebelah kiri.")
    with col2:
        with st.container(border=True):
            st.markdown("**2. Ringkasan Instan**")
            st.caption("Sistem otomatis narik intisari per topik lengkap sama rujukan halamannya.")
    with col3:
        with st.container(border=True):
            st.markdown("**3. Tanya Jawab Anti-Ngarang**")
            st.caption("Tanya bagian yang belum paham. AI cuma jawab sesuai isi file tanpa halusinasi.")
else:
    # Bar Statistik Dokumen Aktif
    info = st.session_state.info_dokumen
    m1, m2, m3 = st.columns(3)
    m1.metric("📄 Dokumen Aktif", info["nama"][:22] + "..." if len(info["nama"]) > 22 else info["nama"])
    m2.metric("📑 Total Halaman", f"{info['halaman']} Halaman")
    m3.metric("🧩 Potongan Konteks", f"{info['chunks']} Bagian")

    st.write("")

    # Pisah Tampilan jadi 2 Tab Biar Rapi
    tab_ringkasan, tab_chat = st.tabs(["📌 Ringkasan Poin Penting", "💬 Tanya Jawab Materi"])

    with tab_ringkasan:
        with st.container(border=True):
            st.markdown(st.session_state.ringkasan)
        st.download_button(
            label="⬇️ Download Catatan Ringkasan (.md)",
            data=st.session_state.ringkasan,
            file_name=f"Ringkasan_{info['nama'].replace('.pdf', '')}.md",
            mime="text/markdown"
        )

    with tab_chat:
        st.caption("💡 Coba pertanyaan cepat:")
        q1, q2, q3 = st.columns(3)
        if q1.button("Apa poin paling penting di file ini?", use_container_width=True):
            st.session_state.pending_prompt = "Apa saja poin paling penting yang dibahas di dokumen ini?"
            st.rerun()
        if q2.button("Bikin 3 soal latihan dari materi", use_container_width=True):
            st.session_state.pending_prompt = "Buatkan 3 soal latihan singkat beserta jawabannya berdasarkan isi dokumen ini."
            st.rerun()
        if q3.button("Rangkum tugas atau deadline", use_container_width=True):
            st.session_state.pending_prompt = "Apakah ada tugas, target, atau deliverable yang disebutkan di dokumen ini?"
            st.rerun()

        st.divider()

        for msg in st.session_state.messages:
            with st.chat_message(msg["role"]):
                st.markdown(msg["content"])

        prompt_manual = st.chat_input("Tanya isi materi PDF di sini...")
        prompt = st.session_state.pending_prompt or prompt_manual
        st.session_state.pending_prompt = None

        if prompt:
            st.session_state.messages.append({"role": "user", "content": prompt})
            with st.chat_message("user"):
                st.markdown(prompt)

            with st.chat_message("assistant"):
                with st.spinner("Nyari rujukan di dokumen..."):
                    konteks = cari_konteks_relevan(st.session_state.chunks, prompt)
                    jawaban = jawab_pertanyaan(prompt, konteks)
                    st.markdown(jawaban)

            st.session_state.messages.append({"role": "assistant", "content": jawaban})