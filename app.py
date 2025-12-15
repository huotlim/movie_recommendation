import streamlit as st
import pandas as pd
import requests
import pickle

# Load the processed data and similarity matrix
with open('movie_data.pkl', 'rb') as file:
    movies, cosine_sim = pickle.load(file)

# Function to get movie recommendations
def get_recommendations(title, cosine_sim=cosine_sim):
    idx = movies[movies['title'] == title].index[0]
    sim_scores = list(enumerate(cosine_sim[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
    sim_scores = sim_scores[1:11]
    movie_indices = [i[0] for i in sim_scores]
    return movies[['title', 'movie_id']].iloc[movie_indices]

# Fetch movie poster from TMDB API
def fetch_poster(movie_id):
    api_key = '7b995d3c6fd91a2284b4ad8cb390c7b8'
    url = f'https://api.themoviedb.org/3/movie/{movie_id}?api_key={api_key}'
    response = requests.get(url)
    data = response.json()
    poster_path = data.get('poster_path')
    if poster_path:
        return f"https://image.tmdb.org/t/p/w500{poster_path}"
    else:
        return "https://via.placeholder.com/200x300.png?text=No+Poster"

# --- Sci-Fi Themed CSS ---
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Exo+2:wght@300;400;700&display=swap');
    
    /* Background and main styling */
    .stApp {
        background: linear-gradient(135deg, #0c0c1e 0%, #1a1a3e 25%, #2d2d5c 50%, #1a1a3e 75%, #0c0c1e 100%);
        background-size: 400% 400%;
        animation: gradientShift 15s ease infinite;
    }
    
    @keyframes gradientShift {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    
    /* Floating particles effect */
    .stApp::before {
        content: '';
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background-image: 
            radial-gradient(2px 2px at 20px 30px, #00ffff, transparent),
            radial-gradient(2px 2px at 40px 70px, #ff00ff, transparent),
            radial-gradient(1px 1px at 90px 40px, #00ff00, transparent),
            radial-gradient(1px 1px at 130px 80px, #ffff00, transparent),
            radial-gradient(2px 2px at 160px 30px, #ff0080, transparent);
        background-repeat: repeat;
        background-size: 200px 100px;
        animation: sparkle 20s linear infinite;
        opacity: 0.3;
        pointer-events: none;
        z-index: -1;
    }
    
    @keyframes sparkle {
        0% { transform: translateY(0px); }
        100% { transform: translateY(-200px); }
    }
    
    /* Title styling */
    h1 {
        font-family: 'Orbitron', monospace !important;
        font-weight: 900 !important;
        text-align: center !important;
        background: linear-gradient(45deg, #00ffff, #ff00ff, #00ff00, #ffff00);
        background-size: 400% 400%;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        animation: rainbowText 3s ease-in-out infinite;
        font-size: 3.5rem !important;
        text-shadow: 0 0 30px rgba(0, 255, 255, 0.8);
        margin-bottom: 2rem !important;
    }
    
    @keyframes rainbowText {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    
    /* Selectbox styling */
    .stSelectbox > div > div > div {
        background: rgba(0, 20, 40, 0.8) !important;
        border: 2px solid #00ffff !important;
        border-radius: 15px !important;
        box-shadow: 0 0 20px rgba(0, 255, 255, 0.5) !important;
        backdrop-filter: blur(10px) !important;
    }
    
    .stSelectbox > div > div > div > select {
        background: transparent !important;
        color: #00ffff !important;
        font-family: 'Exo 2', sans-serif !important;
        font-weight: 700 !important;
        font-size: 1.2rem !important;
        text-shadow: 0 0 10px rgba(0, 255, 255, 0.8) !important;
    }
    
    /* Button styling */
    .stButton > button {
        background: linear-gradient(45deg, #00ffff, #ff00ff) !important;
        color: #000 !important;
        font-family: 'Orbitron', monospace !important;
        font-size: 1.3rem !important;
        font-weight: 700 !important;
        border: none !important;
        border-radius: 25px !important;
        padding: 15px 40px !important;
        box-shadow: 
            0 0 30px rgba(0, 255, 255, 0.7),
            inset 0 0 20px rgba(255, 255, 255, 0.2) !important;
        transition: all 0.3s ease !important;
        text-transform: uppercase !important;
        letter-spacing: 2px !important;
        position: relative !important;
        overflow: hidden !important;
    }
    
    .stButton > button:hover {
        transform: scale(1.1) !important;
        box-shadow: 
            0 0 50px rgba(0, 255, 255, 1),
            inset 0 0 30px rgba(255, 255, 255, 0.3) !important;
        animation: pulse 1s infinite !important;
    }
    
    @keyframes pulse {
        0% { box-shadow: 0 0 30px rgba(0, 255, 255, 0.7); }
        50% { box-shadow: 0 0 60px rgba(0, 255, 255, 1); }
        100% { box-shadow: 0 0 30px rgba(0, 255, 255, 0.7); }
    }
    
    /* Movie card styling */
  
    
    .movie-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(0, 255, 255, 0.4), transparent);
        transition: left 0.5s ease;
    }
    
    .movie-card:hover::before {
        left: 100%;
    }
    
    .movie-card:hover {
        transform: translateY(-10px) scale(1.05) !important;
        border: 2px solid #00ffff !important;
        box-shadow: 
            0 15px 50px rgba(0, 255, 255, 0.6),
            inset 0 0 30px rgba(255, 255, 255, 0.1) !important;
    }
    
    .movie-title {
        text-align: center !important;
        font-family: 'Exo 2', sans-serif !important;
        font-weight: 700 !important;
        margin-top: 15px !important;
        font-size: 1rem !important;
        color: #00ffff !important;
        text-shadow: 0 0 15px rgba(0, 255, 255, 0.8) !important;
        letter-spacing: 1px !important;
        transition: all 0.3s ease !important;
    }
    
    .movie-title:hover {
        color: #ff00ff !important;
        text-shadow: 0 0 20px rgba(255, 0, 255, 1) !important;
        transform: scale(1.1) !important;
    }
    
    /* Poster styling */
    img {
        border-radius: 15px !important;
        transition: all 0.4s ease !important;
        box-shadow: 0 5px 25px rgba(0, 255, 255, 0.3) !important;
    }
    
    img:hover {
        transform: scale(1.1) !important;
        box-shadow: 0 10px 40px rgba(0, 255, 255, 0.7) !important;
        filter: brightness(1.2) !important;
    }
    
    /* Section headers */
    .recommendation-header {
        font-family: 'Orbitron', monospace !important;
        font-size: 2rem !important;
        text-align: center !important;
        color: #00ffff !important;
        text-shadow: 0 0 25px rgba(0, 255, 255, 0.8) !important;
        margin: 30px 0 !important;
        padding: 20px !important;
        border: 2px solid #00ffff !important;
        border-radius: 20px !important;
        background: rgba(0, 20, 40, 0.5) !important;
        backdrop-filter: blur(10px) !important;
    }
    
    /* Hide Streamlit elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    </style>
""", unsafe_allow_html=True)

# Streamlit UI
st.title("CINEMATIC AI NEXUS ")

selected_movie = st.selectbox("🎬 Initialize Movie Matrix:", movies['title'].values)

if st.button('🔮 GENERATE RECOMMENDATIONS'):
    recommendations = get_recommendations(selected_movie)
    
    st.markdown('<div class="recommendation-header">🌟 NEURAL NETWORK RECOMMENDATIONS 🌟</div>', unsafe_allow_html=True)

    # 2x5 grid layout with enhanced styling
    for i in range(0, 10, 5):
        cols = st.columns(5)
        for col, j in zip(cols, range(i, i+5)):
            if j < len(recommendations):
                movie_title = recommendations.iloc[j]['title']
                movie_id = recommendations.iloc[j]['movie_id']
                poster_url = fetch_poster(movie_id)
                with col:
                    st.markdown('<div class="movie-card">', unsafe_allow_html=True)
                    st.image(poster_url, width=160)
                    st.markdown(f'<div class="movie-title">{movie_title}</div>', unsafe_allow_html=True)
                    st.markdown('</div>', unsafe_allow_html=True)
