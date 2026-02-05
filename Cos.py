import streamlit as st

st.title("Démo Streamlit")
st.write("Bienvenue dans ton premier projet Streamlit !")

name = st.text_input("Ton nom")
if name:
    st.success(f"Salut {name}, ton app fonctionne ! 🎉")
