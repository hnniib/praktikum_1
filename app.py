import streamlit as st

st.title("🍔 Rekomendasi Makanan")

mood = st.selectbox("Mood kamu:", ["Lapar", "Santai", "Sehat"])

if st.button("Pilih Makanan"):
    if mood == "Lapar":
        st.success("Makan : Mie Ayam")
    elif mood == "Santai":
        st.success("Makan: Mie Instan ")
    else:
        st.success("Makan: Salad ")