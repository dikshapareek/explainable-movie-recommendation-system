import streamlit as st
from model import load_data, recommend, random_pick, generate_explanation
from database import load_user, save_user
from ui import netflix_style

netflix_style()

# --- Stop if not logged in ---
if "user" not in st.session_state:
    st.stop()

# --- Reset state ---
if "show_rec" not in st.session_state:
    st.session_state["show_rec"] = False

df = load_data()
user = st.session_state["user"]
user_data = load_user(user)
seen = user_data["movie"].tolist() if not user_data.empty else []

# --- Genre + Duration ---
genres = set()
for g in df['Genre']:
    for i in g.split(", "):
        genres.add(i)

genre = st.selectbox("Genre", sorted(genres))
duration = st.slider("Duration", 60, 180, 120)

# --- Movie Grid ---
def show_movies_grid(movies):
    col1, col2, col3 = st.columns(3)
    cols = [col1, col2, col3]

    for i, (_, row) in enumerate(movies.iterrows()):
        with cols[i]:
            if st.button("Select", key=f"select_{row['Series_Title']}_{i}"):
                st.session_state["selected_movie"] = row["Series_Title"]

            st.image(row["Poster_Link"], use_container_width=True)
            st.markdown(f"### {row['Series_Title']}")
            st.caption(f"⭐ {row['IMDB_Rating']}")
            st.markdown("<br>", unsafe_allow_html=True)

# --- Recommend Button ---
if st.button("Recommend"):
    movies = recommend(df, genre, duration, seen)

    if movies is None or movies.empty:
        st.warning("No movies found 😕 Try different filters!")
        st.session_state["show_rec"] = False
    else:
        st.session_state["movies"] = movies
        st.session_state["show_rec"] = True

# --- Show Results ---
if st.session_state["show_rec"]:

    # ✅ New user onboarding
    if user_data.empty:
        st.info("👋 New here! Start by rating some movies to get better recommendations 🎯")

    # ✅ Explainable AI
    explanation = generate_explanation(user_data, df)
    st.info(explanation)

    st.markdown("### 🎬 Your Recommendations")
    show_movies_grid(st.session_state["movies"])

    # --- Random Pick ---
    if st.button("🎯 Can't decide? We'll pick"):
        m = random_pick(st.session_state["movies"])
        if m is not None:
            selected = m["Series_Title"].values[0]
            st.session_state["selected_movie"] = selected

            st.markdown("---")
            st.markdown("### 🎯 Random Pick Selected")
            st.image(m["Poster_Link"].values[0], use_container_width=True)
            st.markdown(f"### {selected}")
            st.caption(f"⭐ {m['IMDB_Rating'].values[0]}")

    # --- Save Section ---
    if "selected_movie" in st.session_state:
        movie_to_save = st.session_state["selected_movie"]
    else:
        movie_to_save = st.session_state["movies"]["Series_Title"].iloc[0]

    st.markdown("---")
    st.markdown(f"### 🎬 Selected Movie: {movie_to_save}")

    status = st.radio("Status", ["Watching", "Watched"])
    rating = st.slider("Rating", 1, 10)

    if st.button("Save"):
        save_user(user, movie_to_save, rating, status)
        st.success("Saved ✅")