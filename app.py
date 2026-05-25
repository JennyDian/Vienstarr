import streamlit as st 

#mengatur judul tab browser
st.set_page_config(page_title="Aplikasi Pertamaku", page_icon="+")

#Menampilkan judul dan teks di web 
st.title("Aplikasi Streamlit Pertamaku!")
st.write("Halo dunia! Jika kamu bisa melihat halaman ini, berarti kamu sudah **BERHASIL** meng-upload dan mendeploy aplikasi streamlit dari GITHUB.")

st.divider() #Garis pembatas

# Input sederhana
nama = st.text.button("siapa namamu?")

#Tombol Interaktif
if st.button("klik saya!"):
    if nama:
        st.success(f"hal,{nama}! Selamat belajar Streamlit. kamu Hebat")
        st.baloons(
    else:
        st.warning("isi namamu dahulu dikotak atas ya!")
        )