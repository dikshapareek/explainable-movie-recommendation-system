# 🎬 Explainable Movie Recommendation System

An AI-powered movie recommendation system that provides **personalized suggestions with explanations**, built using Python, Pandas, and Streamlit.

🔗 **Live App:** https://explainable-movie-recommendation-system-nsfp8kwnsyakcjynvijdmw.streamlit.app/

---

## 🚀 Features

- 🎯 **Genre & Duration Based Recommendations**
- 🤖 **Personalized Movie Suggestions**
- 🧠 **Explainable AI ("Because you liked...")**
- 👤 **User Authentication (Login/Signup)**
- ⭐ **Rate & Track Movies (Watching / Watched)**
- 📊 **User Profile & Analytics Dashboard**
- 🎭 **Taste Profiling (e.g., "You are a Thriller Lover")**
- 🎲 **Random Movie Picker**
- 🎨 **Netflix-style UI with poster grid layout**

---

## 🧠 How It Works

### 1. Recommendation System
- Filters movies based on:
  - Selected **genre**
  - Preferred **duration range**
- Removes already watched movies
- Returns top 3 randomized suggestions

### 2. Personalized Recommendations
- Identifies **highly rated movies (rating ≥ 7)**
- Extracts dominant genres from user history
- Recommends movies from user's favorite genre

### 3. Explainable AI
- Provides reasoning like:
  > "Because you enjoy Action movies 🎬"

### 4. Taste Profile
- Analyzes user behavior to determine:
  - Favorite movie
  - Preferred duration
  - Top genres
  - User type (e.g., "Comedy Lover")

---

## 🛠️ Tech Stack

- **Frontend:** Streamlit
- **Backend:** Python
- **Data Processing:** Pandas
- **Storage:** CSV files
- **Dataset:** IMDb Top 1000 Movies
- 
