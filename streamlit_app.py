import streamlit as st

# ==================================
# KONFIGURASI HALAMAN
# ==================================

st.set_page_config(
    page_title="Seminar Lingkungan Hidup 2026",
    page_icon="🌿",
    layout="centered"
)

# ==================================
# SESSION STATE
# ==================================

if "counter" not in st.session_state:
    st.session_state.counter = 0

if "total" not in st.session_state:
    st.session_state.total = 0

if "history" not in st.session_state:
    st.session_state.history = []

servers = [
    "SERVER 1",
    "SERVER 2",
    "SERVER 3"
]

# ==================================
# CSS
# ==================================

st.markdown("""
<style>

.block-container{
    max-width:900px;
}

.hero{
    background:linear-gradient(
        135deg,
        #0b3d20,
        #16a34a,
        #22c55e
    );

    color:white;
    padding:50px 25px;
    border-radius:25px;
    text-align:center;
    margin-bottom:25px;
}

.hero-title{
    font-size:clamp(30px,5vw,55px);
    font-weight:800;
    line-height:1.2;
}

.hero-subtitle{
    font-size:20px;
    margin-top:15px;
}

.hero-text{
    font-size:16px;
    line-height:1.8;
    max-width:700px;
    margin:auto;
}

.server-card{
    background:linear-gradient(
        135deg,
        #0f172a,
        #166534
    );

    color:white;
    padding:25px;
    border-radius:20px;
    text-align:center;
    margin-top:20px;
}

.server-name{
    font-size:34px;
    color:#4ade80;
    font-weight:bold;
}

.total-card{
    background:#dcfce7;
    padding:15px;
    border-radius:15px;
    text-align:center;
    margin-top:20px;
    font-size:22px;
    font-weight:bold;
}

.history-box{
    background:white;
    padding:20px;
    border-radius:15px;
    border:1px solid #e5e7eb;
    margin-top:15px;
}

</style>
""", unsafe_allow_html=True)

# ==================================
# HERO
# ==================================

st.markdown("""
<div class="hero">

<div style="font-size:50px;">
🌿
</div>

<div class="hero-title">
Seminar Lingkungan Hidup
<br>
2026
</div>

<div class="hero-subtitle">
Membangun Masa Depan yang Lebih Hijau
</div>

<div class="hero-text">
Bersama menciptakan perubahan nyata melalui edukasi,
inovasi, dan kolaborasi untuk menjaga bumi yang lebih
bersih, sehat, dan berkelanjutan.
</div>

</div>
""", unsafe_allow_html=True)

st.success("✅ Load Balancer Round Robin Aktif")

# ==================================
# FORM
# ==================================

st.subheader("🌱 Form Pendaftaran Peserta")

with st.form("form_pendaftaran"):

    nama = st.text_input("Nama Lengkap")
    nim = st.text_input("NIM")
    email = st.text_input("Email")
    prodi = st.text_input("Program Studi")

    submit = st.form_submit_button(
        "DAFTAR SEMINAR"
    )

# ==================================
# PROSES ROUND ROBIN
# ==================================

if submit:

    server = servers[
        st.session_state.counter % len(servers)
    ]

    st.session_state.counter += 1
    st.session_state.total += 1

    st.session_state.history.append({
        "nama": nama,
        "server": server
    })

    st.success(
        "✅ Pendaftaran Berhasil"
    )

    st.markdown("## 👤 Data Peserta")

    st.write(f"**Nama :** {nama}")
    st.write(f"**NIM :** {nim}")
    st.write(f"**Email :** {email}")
    st.write(f"**Program Studi :** {prodi}")
    st.write("**Status :** Terdaftar")

    st.markdown(
        f"""
        <div class="server-card">

        <h3>LOAD BALANCER</h3>

        <h3>ROUND ROBIN</h3>

        <div class="server-name">
        {server}
        </div>

        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        f"""
        <div class="total-card">
        Total Pendaftar : {st.session_state.total}
        </div>
        """,
        unsafe_allow_html=True
    )

# ==================================
# RIWAYAT REQUEST
# ==================================

if st.session_state.history:

    st.markdown("---")

    st.subheader(
        "📊 Riwayat Distribusi Request"
    )

    for i, item in enumerate(
        st.session_state.history,
        start=1
    ):

        st.markdown(
            f"""
            <div class="history-box">
            <b>Request {i}</b>
            → {item['nama']}
            → <b>{item['server']}</b>
            </div>
            """,
            unsafe_allow_html=True
        )

# ==================================
# QUOTE
# ==================================

st.markdown("---")

st.markdown(
"""
<div style='text-align:center;
font-style:italic;
color:#166534;'>

🌎 Bumi bukan warisan dari leluhur,
melainkan titipan untuk generasi mendatang.

</div>
""",
unsafe_allow_html=True
)