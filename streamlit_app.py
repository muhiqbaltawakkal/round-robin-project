import streamlit as st

st.set_page_config(
    page_title="Seminar Lingkungan Hidup 2026",
    page_icon="🌿",
    layout="centered"
)

if "counter" not in st.session_state:
    st.session_state.counter = 0

servers = [
    "SERVER 1",
    "SERVER 2",
    "SERVER 3"
]

st.title("🌿 Seminar Lingkungan Hidup 2026")

st.markdown("""
### Membangun Masa Depan yang Lebih Hijau

Bersama menciptakan perubahan nyata melalui edukasi,
inovasi, dan kolaborasi untuk menjaga bumi yang lebih
bersih dan berkelanjutan.
""")

nama = st.text_input("Nama Lengkap")
nim = st.text_input("NIM")
email = st.text_input("Email")
prodi = st.text_input("Program Studi")

if st.button("Daftar Seminar"):

    server = servers[
        st.session_state.counter % len(servers)
    ]

    st.session_state.counter += 1

    st.success("Pendaftaran Berhasil")

    st.write("### Data Peserta")
    st.write("Nama :", nama)
    st.write("NIM :", nim)
    st.write("Email :", email)
    st.write("Program Studi :", prodi)

    st.info(f"Load Balancer Round Robin → {server}")