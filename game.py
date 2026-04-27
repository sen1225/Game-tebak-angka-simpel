import streamlit as st

st.title("🎮 Game Tebak Angka")

angka_rahasia = 7

tebakan = st.number_input("Tebak angka (1-10):", min_value=1, max_value=10, step=1)

if st.button("Tebak!"):
    if tebakan == angka_rahasia:
        st.success("🎉 Selamat! Kamu berhasil!")
    elif tebakan == 6 or tebakan == 8:
        st.warning("🔥 Mendekati! Coba lagi!")
    else:
        st.error("❌ Salah! Coba lagi!")