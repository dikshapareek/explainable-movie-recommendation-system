import pandas as pd
import random

def load_data():
    df = pd.read_csv("data/imdb_top_1000.csv")

    df['Runtime'] = df['Runtime'].str.extract(r'(\d+)').astype(float)
    df = df.dropna()

    return df


def recommend(df, genre, duration, seen_movies=[]):

    data = df[df['Genre'].str.contains(genre, case=False)]

    data = data[
        (data['Runtime'] >= duration-20) &
        (data['Runtime'] <= duration+20)
    ]

    # remove watched
    data = data[~data['Series_Title'].isin(seen_movies)]

    # randomize results
    data = data.sample(frac=1)

    return data.head(3)


def random_pick(movies):
    if len(movies) == 0:
        return None
    return movies.sample(1)


def personalized(df, user_data):

    if user_data.empty:
        return None

    # --- Step 1: Filter liked movies ---
    liked = user_data[user_data["rating"] >= 7]

    if liked.empty:
        return None

    # --- Step 2: Build weighted genre score ---
    genre_scores = {}

    for _, row in liked.iterrows():
        movie = row["movie"]
        rating = row["rating"]

        match = df[df["Series_Title"] == movie]

        if not match.empty:
            genres = match.iloc[0]["Genre"].split(", ")

            for g in genres:
                if g not in genre_scores:
                    genre_scores[g] = 0

                # weight = rating (strong signal)
                genre_scores[g] += rating

    # --- Step 3: Sort genres by importance ---
    sorted_genres = sorted(genre_scores, key=genre_scores.get, reverse=True)

    # --- Step 4: Get preferred duration ---
    durations = []
    for movie in liked["movie"]:
        match = df[df["Series_Title"] == movie]
        if not match.empty:
            durations.append(match.iloc[0]["Runtime"])

    avg_duration = sum(durations) / len(durations) if durations else 120

    # --- Step 5: Remove seen movies ---
    seen = user_data["movie"].tolist()

    # --- Step 6: Build candidate pool ---
    candidates = df.copy()

    # Match top 2 genres (strong personalization)
    if len(sorted_genres) >= 2:
        g1, g2 = sorted_genres[0], sorted_genres[1]
        candidates = candidates[
            candidates["Genre"].str.contains(g1, case=False) |
            candidates["Genre"].str.contains(g2, case=False)
        ]
    else:
        candidates = candidates[
            candidates["Genre"].str.contains(sorted_genres[0], case=False)
        ]

    # Match duration preference
    candidates = candidates[
        (candidates["Runtime"] >= avg_duration - 20) &
        (candidates["Runtime"] <= avg_duration + 20)
    ]

    # Remove already watched
    candidates = candidates[~candidates["Series_Title"].isin(seen)]

    # --- Step 7: Add diversity ---
    candidates = candidates.sample(frac=1)

    return candidates.head(3)

def generate_explanation(user_data, df):

    # --- Handle empty or broken data ---
    if user_data is None or user_data.empty:
        return "Start rating movies to get personalized recommendations 🎯"

    if "rating" not in user_data.columns or "movie" not in user_data.columns:
        return "Start rating movies to get personalized recommendations 🎯"

    # --- Get liked movies ---
    liked = user_data[user_data["rating"] >= 7]

    if liked.empty:
        return "Rate more movies to improve recommendations 🎯"

    genres = []

    for movie in liked["movie"]:
        match = df[df["Series_Title"] == movie]
        if not match.empty:
            genres.extend(match.iloc[0]["Genre"].split(", "))

    if not genres:
        return "We are still learning your taste 🎬"

    top_genre = max(set(genres), key=genres.count)

    return f"Because you enjoy **{top_genre}** movies 🎬"
    # --- Genre preference ---
    genre_scores = {}

    for _, row in liked.iterrows():
        movie = row["movie"]
        rating = row["rating"]

        match = df[df["Series_Title"] == movie]

        if not match.empty:
            genres = match.iloc[0]["Genre"].split(", ")

            for g in genres:
                if g not in genre_scores:
                    genre_scores[g] = 0
                genre_scores[g] += rating

    sorted_genres = sorted(genre_scores, key=genre_scores.get, reverse=True)

    top_genres = sorted_genres[:2]

    # --- Duration preference ---
    durations = []
    for movie in liked["movie"]:
        match = df[df["Series_Title"] == movie]
        if not match.empty:
            durations.append(match.iloc[0]["Runtime"])

    avg_duration = int(sum(durations) / len(durations)) if durations else 120

    # --- Build explanation ---
    explanation = "Because you like "

    if len(top_genres) >= 2:
        explanation += f"**{top_genres[0]} & {top_genres[1]} movies** 🎭"
    else:
        explanation += f"**{top_genres[0]} movies** 🎭"

    explanation += f" and prefer **~{avg_duration} min runtime** ⏱"

    return explanation

def get_user_profile(user_data, df):

    if user_data.empty:
        return None

    # --- Avg rating ---
    avg_rating = round(user_data["rating"].mean(), 2)

    # --- Total watched ---
    total_movies = len(user_data)

    # --- Favorite movie ---
    fav_movie = user_data.sort_values(by="rating", ascending=False).iloc[0]["movie"]

    # --- Genre preference ---
    genre_count = {}

    for movie in user_data["movie"]:
        match = df[df["Series_Title"] == movie]
        if not match.empty:
            genres = match.iloc[0]["Genre"].split(", ")
            for g in genres:
                genre_count[g] = genre_count.get(g, 0) + 1

    sorted_genres = sorted(genre_count, key=genre_count.get, reverse=True)
    top_genres = sorted_genres[:3]

    # --- Preferred duration ---
    durations = []
    for movie in user_data["movie"]:
        match = df[df["Series_Title"] == movie]
        if not match.empty:
            durations.append(match.iloc[0]["Runtime"])

    avg_duration = int(sum(durations) / len(durations)) if durations else 120

    return {
        "avg_rating": avg_rating,
        "total_movies": total_movies,
        "favorite_movie": fav_movie,
        "top_genres": top_genres,
        "avg_duration": avg_duration
    }

def get_user_type(user_data, df):

    if user_data.empty:
        return "Explorer 🌍"

    genre_count = {}

    for movie in user_data["movie"]:
        match = df[df["Series_Title"] == movie]
        if not match.empty:
            genres = match.iloc[0]["Genre"].split(", ")
            for g in genres:
                genre_count[g] = genre_count.get(g, 0) + 1

    if not genre_count:
        return "Explorer 🌍"

    top_genre = max(genre_count, key=genre_count.get)

    return f"{top_genre} Lover 🎭"