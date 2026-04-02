import streamlit as st
from ui import netflix_style

# Apply theme
netflix_style()

# Stop if not logged in
if "user" not in st.session_state:
    st.stop()

# Centered Title
st.markdown("<h1 style='text-align: center;'>🏠 Home</h1>", unsafe_allow_html=True)
st.markdown(f"<h3 style='text-align: center;'>Welcome {st.session_state['user']} 🎉</h3>", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Explore Section
st.markdown("<h2 style='text-align: center;'>🎬 Explore</h2>", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Create centered buttons
col1, col2, col3, col4, col5 = st.columns([1,2,2,2,1])

with col2:
    if st.button("🎯 Get Recommendations"):
        st.switch_page("pages/2_Recommend.py")

with col3:
    if st.button("🤖 AI Personalized"):
        st.switch_page("pages/3_Personalized.py")

with col4:
    if st.button("👤 Track Movies"):
        st.switch_page("pages/4_Profile.py")

st.markdown("<br><br>", unsafe_allow_html=True)

# Bottom text
st.markdown("<h3 style='text-align: center;'>🍿 Start watching your next favorite movie!</h3>", unsafe_allow_html=True)