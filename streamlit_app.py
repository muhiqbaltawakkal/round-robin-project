import streamlit as st
import pandas as pd
import os

# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="Load Balancer Simulator",
    page_icon="🌿",
    layout="wide"
)

# ==================================================
# SESSION STATE
# ==================================================

if "rr_counter" not in st.session_state:
    st.session_state.rr_counter = 0

if "total_request" not in st.session_state:
    st.session_state.total_request = 0

if "history" not in st.session_state:
    st.session_state.history = []

if "connections" not in st.session_state:
    st.session_state.connections = {
        "SERVER 1": 0,
        "SERVER 2": 0,
        "SERVER 3": 0
    }

if "last_server" not in st.session_state:
    st.session_state.last_server = "-"

if "last_algorithm" not in st.session_state:
    st.session_state.last_algorithm = "-"

servers = [
    "SERVER 1",
    "SERVER 2",
    "SERVER 3"
]

# ==================================================
# CSS PREMIUM
# ==================================================

st.markdown("""
<style>

.block-container{
    max-width:1200px;
    padding-top:2rem;
}

.hero{

    background:linear-gradient(
    135deg,
    #022c22,
    #065f46,
    #16a34a
    );

    padding:70px;

    border-radius:35px;

    text-align:center;

    color:white;

    box-shadow:
    0 20px 60px rgba(0,0,0,.20);

    margin-bottom:35px;
}

.hero-badge{

    display:inline-block;

    padding:10px 25px;

    border-radius:50px;

    background:rgba(255,255,255,.15);

    font-weight:600;

    margin-bottom:20px;
}

.hero-title{

    font-size:65px;

    font-weight:900;

    line-height:1.1;
}

.hero-subtitle{

    font-size:26px;

    margin-top:15px;
}

.hero-text{

    margin-top:20px;

    font-size:18px;

    opacity:.95;
}

.server-card{

    background:linear-gradient(
    135deg,
    #0f172a,
    #111827,
    #166534
    );

    color:white;

    padding:45px;

    border-radius:30px;

    text-align:center;

    box-shadow:
    0 20px 50px rgba(0,0,0,.20);
}

.server-card h1{

    font-size:70px;

    color:#4ade80;

    margin-top:10px;

    margin-bottom:10px;
}

.status-box{

    background:white;

    padding:20px;

    border-radius:20px;

    box-shadow:
    0 5px 20px rgba(0,0,0,.08);

    text-align:center;
}

.footer{

    text-align:center;

    color:#64748b;

    margin-top:30px;

    padding:20px;
}

</style>
""", unsafe_allow_html=True)

# ==================================================
# HERO
# ==================================================

st.markdown("""
<div class="hero">

<div class="hero-badge">
🌿 SEMINAR NASIONAL 2026
</div>

<div class="hero-title">
Seminar Lingkungan Hidup 2026
</div>

<div class="hero-subtitle">
Load Balancer Simulator
</div>

<div class="hero-text">

Implementasi dan Analisis Algoritma
Round Robin dan Least Connection
pada Sistem Pendaftaran Seminar
Berbasis Streamlit

</div>

</div>
""", unsafe_allow_html=True)

# ==================================================
# METRIC
# ==================================================

rr_total = len([
    x for x in st.session_state.history
    if x["Algoritma"] == "Round Robin"
])

lc_total = len([
    x for x in st.session_state.history
    if x["Algoritma"] == "Least Connection"
])

m1,m2,m3,m4 = st.columns(4)

m1.metric(
    "📨 Total Request",
    st.session_state.total_request
)

m2.metric(
    "🖥️ Server Aktif",
    3
)

m3.metric(
    "🔄 Round Robin",
    rr_total
)

m4.metric(
    "⚡ Least Connection",
    lc_total
)

st.markdown("<br>", unsafe_allow_html=True)

# ==================================================
# FORM & RESULT
# ==================================================

left,right = st.columns([1,1])

with left:

    st.subheader(
        "🌱 Form Pendaftaran Peserta"
    )

    algoritma = st.selectbox(
        "Pilih Algoritma",
        [
            "Round Robin",
            "Least Connection"
        ]
    )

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

with right:

    st.subheader(
        "🎯 Server Terpilih"
    )

    st.markdown(
        f"""
        <div class="server-card">

        <h3>
        SERVER YANG MELAYANI
        </h3>

        <h1>
        {st.session_state.last_server}
        </h1>

        <p>
        Algoritma :
        {st.session_state.last_algorithm}
        </p>

        </div>
        """,
        unsafe_allow_html=True
    )

# ==================================================
# PROCESS
# ==================================================

if submit:

    if algoritma == "Round Robin":

        server = servers[
            st.session_state.rr_counter
            % len(servers)
        ]

        st.session_state.rr_counter += 1

    else:

        server = min(
            st.session_state.connections,
            key=st.session_state.connections.get
        )

        st.session_state.connections[server] += 1

    st.session_state.total_request += 1

    st.session_state.last_server = server
    st.session_state.last_algorithm = algoritma

    data = {

        "Nama": nama,
        "NIM": nim,
        "Email": email,
        "Program Studi": prodi,
        "Algoritma": algoritma,
        "Server": server
    }

    st.session_state.history.append(
        data
    )

    st.success(
        f"✅ Pendaftaran berhasil diproses oleh {server}"
    )

    st.rerun()

# ==================================================
# STATUS SERVER
# ==================================================

st.markdown("---")

st.subheader(
    "📡 Status Server"
)

c1,c2,c3 = st.columns(3)

servers_status = list(
    st.session_state.connections.items()
)

with c1:
    st.metric(
        servers_status[0][0],
        servers_status[0][1]
    )

with c2:
    st.metric(
        servers_status[1][0],
        servers_status[1][1]
    )

with c3:
    st.metric(
        servers_status[2][0],
        servers_status[2][1]
    )

# ==================================================
# HISTORY
# ==================================================

if st.session_state.history:

    st.markdown("---")

    st.subheader(
        "📊 Riwayat Distribusi Request"
    )

    df = pd.DataFrame(
        st.session_state.history
    )

    st.dataframe(
        df,
        use_container_width=True
    )

    os.makedirs(
        "results",
        exist_ok=True
    )

    rr_df = df[
        df["Algoritma"]
        == "Round Robin"
    ]

    lc_df = df[
        df["Algoritma"]
        == "Least Connection"
    ]

    rr_df.to_csv(
        "results/rr_result.csv",
        index=False
    )

    lc_df.to_csv(
        "results/lc_result.csv",
        index=False
    )

# ==================================================
# FOOTER
# ==================================================

st.markdown(
"""
<hr>

<div class="footer">

🌿 Load Balancer Simulator <br>

Round Robin & Least Connection <br>

Seminar Lingkungan Hidup 2026

</div>
""",
unsafe_allow_html=True
)