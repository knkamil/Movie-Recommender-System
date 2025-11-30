import streamlit as st
import pickle
import pandas as pd
import os

# ---------------- ENHANCED DARK MODE THEME ----------------
dark_mode_css = """
<style>
/* Remove Streamlit top padding */
.main > div {
    padding-top: 0rem !important;
}

/* Hide Streamlit default header */
header[data-testid="stHeader"] {
    background: none !important;
    height: 0px !important;
    padding: 0 !important;
    margin: 0 !important;
    visibility: hidden !important;
}

/* Remove the empty white space above the app */
.block-container {
    padding-top: 0 !important;
    margin-top: -40px !important;
}

/* Background */
body, .stApp {
    background-color: #0E1117 !important;
    color: #FFFFFF !important;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #161A23 !important;
}

/* Titles & headers */
h1, h2, h3, h4, h5, h6 {
    color: #FFFFFF !important;
}

/* Dropdowns */
div[data-baseweb="select"] > div {
    background-color: #161A23 !important;
    color: white !important;
}

/* Text inside dropdown */
div[data-baseweb="select"] * {
    color: white !important;
}

/* Buttons */
button[kind="primary"], .stButton > button {
    background-color: #4A4F61 !important;
    color: white !important;
    border-radius: 8px;
}

button:hover {
    background-color: #6A6F85 !important;
}

/* Genre Buttons */
.stButton button {
    background-color: #2B2F3A !important;
    color: #FFFFFF !important;
    border: 1px solid #3A3F4F !important;
}

.stButton button:hover {
    background-color: #3A3F4F !important;
}

/* Recommendation box style */
div[data-testid="stMarkdown"] {
    color: #EAEAEA !important;
}

/* ==================== ANIMATED TITLE ==================== */
.animated-title {
    text-align: center;
    font-size: 60px !important;
    font-weight: 900 !important;
    background: linear-gradient(45deg, #ff006e, #8338ec, #3a86ff, #06ffa5, #ff006e) !important;
    background-size: 400% 400% !important;
    -webkit-background-clip: text !important;
    -webkit-text-fill-color: transparent !important;
    background-clip: text !important;
    animation: gradientWave 5s ease infinite, floatTitle 3s ease-in-out infinite, pulseGlow 2s ease-in-out infinite !important;
    margin-top: 50px !important;
    margin-bottom: 30px !important;
    padding-top: 30px !important;
    filter: drop-shadow(0 0 30px rgba(255, 0, 110, 0.6)) 
            drop-shadow(0 0 50px rgba(131, 56, 236, 0.4)) !important;
}

@keyframes gradientWave {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

@keyframes floatTitle {
    0%, 100% { transform: translateY(0px) scale(1); }
    50% { transform: translateY(-12px) scale(1.02); }
}

@keyframes pulseGlow {
    0%, 100% { 
        filter: drop-shadow(0 0 20px rgba(255, 0, 110, 0.5)) 
                drop-shadow(0 0 40px rgba(131, 56, 236, 0.3));
    }
    50% { 
        filter: drop-shadow(0 0 40px rgba(255, 0, 110, 0.9)) 
                drop-shadow(0 0 60px rgba(131, 56, 236, 0.6))
                drop-shadow(0 0 80px rgba(58, 134, 255, 0.4));
    }
}

/* ==================== RECOMMEND BUTTON ==================== */
.recommend-wrapper .stButton > button {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%) !important;
    color: white !important;
    border-radius: 15px !important;
    padding: 18px 50px !important;
    font-weight: 700 !important;
    font-size: 20px !important;
    border: 3px solid rgba(255, 255, 255, 0.3) !important;
    transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275) !important;
    box-shadow: 0 6px 20px rgba(102, 126, 234, 0.5), 
                0 0 40px rgba(118, 75, 162, 0.4),
                inset 0 1px 0 rgba(255, 255, 255, 0.2) !important;
    position: relative !important;
    overflow: hidden !important;
    text-transform: uppercase !important;
    letter-spacing: 2px !important;
    cursor: pointer !important;
}

/* Shimmer effect */
.recommend-wrapper .stButton > button::before {
    content: '' !important;
    position: absolute !important;
    top: -50% !important;
    left: -50% !important;
    width: 200% !important;
    height: 200% !important;
    background: linear-gradient(
        45deg,
        transparent 30%,
        rgba(255, 255, 255, 0.4) 50%,
        transparent 70%
    ) !important;
    transform: rotate(45deg) !important;
    transition: all 0.6s !important;
}

/* Hover effect */
.recommend-wrapper .stButton > button:hover {
    background: linear-gradient(135deg, #764ba2 0%, #667eea 50%, #f093fb 100%) !important;
    transform: translateY(-5px) scale(1.08) !important;
    box-shadow: 0 12px 35px rgba(102, 126, 234, 0.8), 
                0 0 60px rgba(118, 75, 162, 0.7),
                0 0 80px rgba(240, 147, 251, 0.5),
                inset 0 1px 0 rgba(255, 255, 255, 0.3) !important;
    border-color: rgba(255, 255, 255, 0.6) !important;
}

/* Shimmer animation on hover */
.recommend-wrapper .stButton > button:hover::before {
    left: 150% !important;
}

/* Active/Click state */
.recommend-wrapper .stButton > button:active {
    transform: translateY(-2px) scale(1.05) !important;
    box-shadow: 0 6px 20px rgba(102, 126, 234, 0.6) !important;
}

/* Continuous pulse animation */
@keyframes buttonPulse {
    0%, 100% {
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.5), 
                    0 0 40px rgba(118, 75, 162, 0.4);
    }
    50% {
        box-shadow: 0 6px 25px rgba(102, 126, 234, 0.7), 
                    0 0 50px rgba(118, 75, 162, 0.6);
    }
}

.recommend-wrapper .stButton > button {
    animation: buttonPulse 2s ease-in-out infinite !important;
}

</style>
"""

st.markdown(dark_mode_css, unsafe_allow_html=True)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR = os.path.join(BASE_DIR, '..', 'models')

# ---------------- Load Models ----------------
content_sim = pickle.load(open(os.path.join(MODEL_DIR, "similarity.pkl"), "rb"))
collab_sim = pickle.load(open(os.path.join(MODEL_DIR, "similarity_collab.pkl"), "rb"))
movies_df = pickle.load(open(os.path.join(MODEL_DIR, "tmdb_movies.pkl"), "rb"))

def recommend_content(movie_title, num=5, genre_filter=None):
    try:
        df = movies_df.copy()

        if genre_filter:
            df = df[df['genres'].apply(lambda x: genre_filter in x if isinstance(x, list) else False)]

        if movie_title not in df['title'].values:
            return ["Movie not found in this genre"]

        global_idx = movies_df[movies_df['title'] == movie_title].index[0]
        sim_scores = list(enumerate(content_sim[global_idx]))
        sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)[1:num+1]
        movie_indices = [i[0] for i in sim_scores]

        return [movies_df['title'].iloc[i] for i in movie_indices if movies_df['title'].iloc[i] in df['title'].values][:num]

    except Exception as e:
        return [f"Error generating content-based recommendations: {str(e)}"]


def normalize_title(title):
    if "(" in title and title.endswith(")"):
        return title.rsplit("(", 1)[0].strip()
    return title.strip()


def recommend_collab(movie_title, num=5):
    clean = normalize_title(movie_title)
    normalized_cols = {normalize_title(c): c for c in collab_sim.columns}

    if clean not in normalized_cols:
        return ["Movie not found in collaborative model"]

    original_title = normalized_cols[clean]
    similar_movies = collab_sim[original_title].sort_values(ascending=False)[1:num+1]

    return [normalize_title(m) for m in similar_movies.index.tolist()]


# ---------------- Streamlit UI ----------------
st.set_page_config(page_title="Movie Recommender", page_icon="🎬", layout="wide")

# Title with animation class
st.markdown('<h1 class="animated-title">🎬 Movie Recommender System</h1>', unsafe_allow_html=True)

st.markdown("Select a movie and genre to get personalized recommendations.")

# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.image("logo.png", width=200)

    st.markdown("### 🔍 Recommendation Method")
    method = st.selectbox(
        "Choose Technique:",
        ["Content-Based", "Collaborative Filtering"]
    )

    st.markdown("---")
    st.markdown("### 👨‍🏫 Project Info")
    st.write("**Institution:** Thrive Africa")
    st.write("**Course:** Machine Learning & AI")
    st.write("**Group:** Group 6")
    st.write("**Facilitator:** Fielami Emmanuel David")


# ---------------- GENRE FILTER ----------------
st.subheader("🎭 Filter by Genre")

genres = sorted({g for sublist in movies_df['genres'].dropna() for g in sublist})
genre_selected = st.session_state.get("genre_selected", None)

cols_per_row = 6
for i in range(0, len(genres), cols_per_row):
    cols = st.columns(cols_per_row)
    for j, genre in enumerate(genres[i:i+cols_per_row]):
        if cols[j].button(genre):
            st.session_state.genre_selected = genre
            genre_selected = genre

if genre_selected:
    st.markdown(f"**Selected Genre:** `{genre_selected}`")
else:
    st.markdown("No genre selected — showing all movies.")


# ---------------- MOVIE SELECTION ----------------
st.subheader("🎥 Choose a Movie")

if genre_selected:
    filtered_movies = movies_df[movies_df['genres'].apply(lambda x: genre_selected in x if isinstance(x, list) else False)]
else:
    filtered_movies = movies_df

selected_movie = st.selectbox("Movie:", filtered_movies['title'].values)


# ---------------- RECOMMENDATION BUTTON ----------------
st.markdown('<div class="recommend-wrapper">', unsafe_allow_html=True)
clicked = st.button("🚀 Recommend")
st.markdown('</div>', unsafe_allow_html=True)

if clicked:
    if method == "Content-Based":
        recommendations = recommend_content(selected_movie, genre_filter=genre_selected)
    else:
        recommendations = recommend_collab(selected_movie)

    st.subheader(f"Top 5 Recommendations for **{selected_movie}**")

    for i, movie in enumerate(recommendations, start=1):
        st.markdown(f"**{i}. {movie}**")

    st.session_state.genre_selected = None