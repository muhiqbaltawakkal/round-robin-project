import streamlit as st

st.set_page_config(
    page_title="Seminar Lingkungan Hidup 2026",
    page_icon="🌿",
    layout="wide"
)

# =========================
# CUSTOM CSS
# =========================

st.markdown("""
<style>

.main{
    background-color:#f8fafc;
}

.hero{
    padding:40px;
    border-radius:25px;
    background:linear-gradient(
        135deg,
        #052e16,
        #166534,
        #22c55e
    );
    color:white;
    text-align:center;
    margin-bottom:30px;
}

.hero h1{
    font-size:55px;
    font-weight:800;
}

.hero p{
    font-size:20px;
}

.card{
    background:white;
    padding:30px;
    border-radius:20px;
    box-shadow:0 10px 25px rgba(0,0,0,0.08);
}

.server{
    background:linear-gradient(
        135deg,
        #0f172a,
        #166534
    );
    color:white;
    text-align:center;
    padding:30px;
    border-radius:20px;
}

.stat{
    background:#dcfce7;
    padding:15px;
    border-radius:12px;
    text-align:center;
    font-size:22px;
    font-weight:bold;
}

</style>
""", unsafe_allow_html=True)

# =========================
# SESSION STATE
# =========================

if "counter" not in st.session_state:
    st.session_state.counter = 0

if "total" not in st.session_state:
    st.session_state.total = 0

servers = [
    "SERVER 1",
    "SERVER 2",
    "SERVER 3"
]

# =========================
# HERO
# =========================

st.markdown("""
<div class="hero">
<h1>🌿 Seminar Lingkungan Hidup 2026</h1>

<p>
Membangun Masa Depan yang Lebih Hijau
</p>

<p>
Bersama menciptakan perubahan nyata melalui edukasi,
inovasi, dan kolaborasi untuk menjaga bumi yang lebih
bersih, sehat, dan berkelanjutan.
</p>
</div>
""", unsafe_allow_html=True)

# =========================
# FORM
# =========================

st.subheader("🌱 Form Pendaftaran Peserta")

with st.form("pendaftaran"):

    nama = st.text_input("Nama Lengkap")
    nim = st.text_input("NIM")
    email = st.text_input("Email")
    prodi = st.text_input("Program Studi")

    submit = st.form_submit_button(
        "DAFTAR SEMINAR"
    )

if submit:

    server = servers[
        st.session_state.counter % len(servers)
    ]

    st.session_state.counter += 1
    st.session_state.total += 1

    st.success(
        "✅ Pendaftaran Berhasil"
    )

    col1, col2 = st.columns([2,1])

    with col1:

        st.markdown("## 👤 Data Peserta")

        st.write("**Nama :**", nama)
        st.write("**NIM :**", nim)
        st.write("**Email :**", email)
        st.write("**Program Studi :**", prodi)
        st.write("**Status :** Terdaftar")

    with col2:

        st.markdown(
            f"""
            <div class="server">
            <h4>LOAD BALANCER</h4>
            <h2>ROUND ROBIN</h2>
            <h1>{server}</h1>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown(
        f"""
        <div class="stat">
        Total Pendaftar : {st.session_state.total}
        </div>
        """,
        unsafe_allow_html=True
    )

st.markdown("---")

st.info(
    "🌎 Bumi bukan warisan dari leluhur, "
    "melainkan titipan untuk generasi mendatang."
)