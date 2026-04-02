import streamlit as st
from database import load_user
from model import load_data, get_user_profile
from ui import netflix_style
from model import get_user_type

netflix_style()

if "user" not in st.session_state:
    st.stop()

user = st.session_state["user"]

df = load_data()
data = load_user(user)

st.title("👤 Profile")

if data.empty:
    st.info("No data yet. Start rating movies 🎬")

else:
    # --- Basic Stats ---
    st.markdown("## 📊 Your Activity")

    col1, col2 = st.columns(2)
    col1.metric("Movies Watched", len(data))
    col2.metric("Avg Rating", round(data["rating"].mean(), 2))

    # --- Taste Profile ---
    profile = get_user_profile(data, df)

    if profile:
        st.markdown("---")
        st.markdown("## 🎯 Your Taste Profile")

        col1, col2 = st.columns(2)

        col1.metric("Favorite Movie", profile["favorite_movie"])
        col2.metric("Preferred Duration", f"{profile['avg_duration']} min")

        st.markdown("### 🎭 Top Genres")

    if profile["top_genres"]:
        st.write(", ".join(profile["top_genres"]))
    else:
        st.write("Not enough data yet")
        user_type = get_user_type(data, df)
        st.success(f"🔥 You are a **{user_type}**")

    # --- Full Data ---
    st.markdown("---")
    st.markdown("## 📄 Your Movie History")
    st.dataframe(data)