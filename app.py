import streamlit as st
from auth import login, signup
from ui import netflix_style

netflix_style()

st.set_page_config(page_title="Movie App")

st.title("🎬 Movie App")

menu = ["Login","Signup"]
choice = st.sidebar.selectbox("Menu", menu)

if choice=="Login":
    u = st.text_input("Username")
    p = st.text_input("Password", type="password")

    if st.button("Login"):
        if login(u,p):
            st.session_state["user"]=u
            st.success("Logged in")
            st.switch_page("pages/1_Home.py")
        else:
            st.error("Wrong credentials")

else:
    u = st.text_input("New Username")
    p = st.text_input("New Password", type="password")

    if st.button("Signup"):
        if signup(u,p):
            st.success("Account created")
        else:
            st.warning("User exists")