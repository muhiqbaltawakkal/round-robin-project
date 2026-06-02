import streamlit as st

st.set_page_config(
    page_title="Seminar Lingkungan Hidup 2026",
    page_icon="🌿",
    layout="centered"
)

# ==========================
# SESSION
# ==========================

if "counter" not in st.session_state:
    st.session_state.counter = 0

if "total" not in st.session_state:
    st.session_state.total = 0

servers = [
    "SERVER 1",
    "SERVER 2",
    "SERVER 3"
]

# ==========================
# CSS
# ==========================

st.markdown("""
<style>

.block-container{
    max-width:900px;
    padding-top:1rem;
}

.hero{
    background:linear-gradient(
        135deg,
        #0b3d20,
        #16a34a,
        #22c55e
    );

    color:white;

    border-radius:25px;

    padding:50px 25px;

    text-align:center;

    box-shadow:
    0 10px 30px rgba(0,0,0,.15);

    margin-bottom:30px;
}

.logo{
    font-size:55px;
    margin-bottom:10px;
}

.hero-title{
    font-size:clamp(30px,5vw,58px);
    font-weight:800;
    line-height:1.2;
    margin-bottom:15px;
}

.hero-subtitle{
    font-size:clamp(18px,3vw,28px);
    margin-bottom:20px;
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
    color:#4ade80;
    font-size:34px;
    font-weight:bold;
}

.total-card{

    background:#dcfce7;

    border-radius:15px;

    padding:15px;

    text-align:center;

    margin-top:20px;

    font-size:22px;

    font-weight:bold;
}

.quote{

    text-align:center;

    font-style:italic;

    color:#166534;

    margin-top:20px;
}

@media (max-width:768px){

.hero{
    padding:35px 18px;
}

.logo{
    font-size:45px;
}

.hero-title{
    font-size:34px;
}

.hero-subtitle{
    font-size:18px;
}

.hero-text{
    font-size:15px;
}

.server-name{
    font-size:28px;
}

}

</style>
""", unsafe_allow_html=True)

# ==========================
# HERO
# ==========================

st.markdown("""
<div class="hero">

<div class="logo">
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
bersih, sehat, dan berkelanjutan bagi generasi mendatang.
</div>

</div>
""", unsafe_allow_html=True)

# ==========================
# FORM
# ==========================

st.subheader("🌱 Form Pendaftaran Peserta")

with st.form("form_pendaftaran"):

    nama = st.text_input(
        "Nama Lengkap"
    )

    nim = st.text_input(
        "NIM"
    )

    email = st.text_input(
        "Email"
    )

    prodi = st.text_input(
        "Program Studi"
    )

    submit = st.form_submit_button(
        "DAFTAR SEMINAR"
    )

# ==========================
# HASIL
# ==========================

if submit:

    server = servers[
        st.session_state.counter % len(servers)
    ]

    st.session_state.counter += 1
    st.session_state.total += 1

    st.success(
        "✅ Pendaftaran Berhasil"
    )

    st.markdown("### 👤 Data Peserta")

    st.write(
        f"**Nama :** {nama}"
    )

    st.write(
        f"**NIM :** {nim}"
    )

    st.write(
        f"**Email :** {email}"
    )

    st.write(
        f"**Program Studi :** {prodi}"
    )

    st.write(
        "**Status :** Terdaftar"
    )

    st.markdown(
        f'''
        <div class="server-card">

        <h4>
        LOAD BALANCER
        </h4>

        <h4>
        ROUND ROBIN
        </h4>

        <div class="server-name">
        {server}
        </div>

        </div>
        ''',
        unsafe_allow_html=True
    )

    st.markdown(
        f'''
        <div class="total-card">
        Total Pendaftar :
        {st.session_state.total}
        </div>
        ''',
        unsafe_allow_html=True
    )

st.markdown("---")

st.markdown("""
<div class="quote">

❝ Bumi bukan warisan dari leluhur,
melainkan titipan untuk generasi mendatang. ❞

</div>
""", unsafe_allow_html=True)