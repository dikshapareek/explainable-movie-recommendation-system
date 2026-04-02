import streamlit as st
from model import load_data, personalized, random_pick, generate_explanation, get_user_type
from database import load_user, save_user
from ui import netflix_style

netflix_style()

# --- Stop if not logged in ---
if "user" not in st.session_state:
    st.stop()

df = load_data()
user = st.session_state["user"]
user_data = load_user(user)

# --- Reset state ---
if "show_personalized" not in st.session_state:
    st.session_state["show_personalized"] = False

st.title("🤖 Personalized Picks")

# --- Function to display movies ---
def show_personalized_grid(movies):
    col1, col2, col3 = st.columns(3)
    cols = [col1, col2, col3]

    for i, (_, row) in enumerate(movies.iterrows()):
        with cols[i]:
            if st.button("Select", key=f"p_select_{row['Series_Title']}_{i}"):
                st.session_state["selected_personalized_movie"] = row["Series_Title"]

            st.image(row["Poster_Link"], use_container_width=True)
            st.markdown(f"### {row['Series_Title']}")
            st.caption(f"⭐ {row['IMDB_Rating']}")
            st.markdown("<br>", unsafe_allow_html=True)

# --- Get Recommendations ---
if st.button("Get Recommendations"):
    movies = personalized(df, user_data)
    st.session_state["personalized_movies"] = movies
    st.session_state["show_personalized"] = True

# --- Show results ---
if st.session_state["show_personalized"]:

    if st.session_state["personalized_movies"] is None:
        st.warning("Rate more movies to get personalized recommendations 🎯")

    else:
        # ✅ WOW FEATURE (correct placement)
        user_type = get_user_type(user_data, df)
        st.success(f"🔥 You are a **{user_type}**")

        # ✅ Explainable AI
        explanation = generate_explanation(user_data, df)
        st.info(explanation)

        st.markdown("### 🎬 Your Personalized Recommendations")
        show_personalized_grid(st.session_state["personalized_movies"])

        # --- Random pick ---
        if st.button("🎯 Can't decide? We'll pick for you"):
            m = random_pick(st.session_state["personalized_movies"])
            if m is not None:
                selected = m["Series_Title"].values[0]
                st.session_state["selected_personalized_movie"] = selected

                st.markdown("---")
                st.markdown("### 🎯 Random Pick Selected")

                st.image(m["Poster_Link"].values[0], use_container_width=True)
                st.markdown(f"### {selected}")
                st.caption(f"⭐ {m['IMDB_Rating'].values[0]}")

        # --- Save Section ---
        if "selected_personalized_movie" in st.session_state:
            movie_to_save = st.session_state["selected_personalized_movie"]
        else:
            movie_to_save = st.session_state["personalized_movies"]["Series_Title"].iloc[0]

        st.markdown("---")
        st.markdown(f"### 🎬 Selected Movie: {movie_to_save}")

        status = st.radio("Status", ["Watching", "Watched"])
        rating = st.slider("Rating", 1, 10)

        if st.button("Save"):
            save_user(user, movie_to_save, rating, status)
            st.success("Saved ✅")