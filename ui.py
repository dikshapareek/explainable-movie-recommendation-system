import streamlit as st

def netflix_style():
    st.markdown("""
    <style>
    
    .stApp {
        background-color: #0e1117;
        color: white;
    }

    section[data-testid="stSidebar"] {
        background-color: #141414;
    }

    h1, h2, h3, h4 {
        color: white !important;
    }

    .stButton>button {
    background-color: #e50914;
    color: white;
    border-radius: 30px;
    height: 60px;
    width: 100%;
    font-size: 16px;
    font-weight: bold;
    border: none;
    transition: 0.3s;
    }

    .stButton>button:hover {
    background-color: #f40612;
    transform: scale(1.05);
    }
                
    div[data-testid="stMetric"] {
        background-color: #1f1f1f;
        padding: 15px;
        border-radius: 10px;
        text-align: center;
    }

    .stDataFrame {
        background-color: #1f1f1f;
    }
                
                img {
    border-radius: 12px;
    transition: transform 0.3s, box-shadow 0.3s;
}

img:hover {
    transform: scale(1.08);
    box-shadow: 0px 10px 25px rgba(0,0,0,0.5);
}

    </style>
    """, unsafe_allow_html=True)