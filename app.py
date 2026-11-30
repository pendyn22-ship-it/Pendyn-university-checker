import streamlit as st
import pandas as pd

# Page Configuration
st.set_page_config(page_title="Pendyn's University Checker 2027", page_icon="🎓", layout="centered")

# Custom CSS for high-end mobile app styling and cards
st.markdown("""
    <style>
    .main {
        background-color: #f8f9fa;
    }
    .header-banner {
        background: linear-gradient(135deg, #1b5e20 0%, #2e7d32 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 12px;
        margin-bottom: 1.2rem;
        box-shadow: 0 4px 10px rgba(0, 0, 0, 0.08);
    }
    .header-banner h1 {
        color: white !important;
        margin-bottom: 0.3rem;
        font-size: 1.7rem;
    }
    .header-banner p {
        color: #e8f5e9;
        margin: 0;
        font-size: 0.9rem;
    }
    /* Section Card Containers */
    .app-section {
        background-color: #ffffff;
        padding: 1.5rem;
        border-radius: 12px;
        border: 1px solid #e0e0e0;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04);
        margin-bottom: 1.5rem;
    }
    .app-section h3 {
        color: #1b5e20;
        margin-top: 0;
        font-size: 1.2rem;
        border-bottom: 2px solid #e8f5e9;
        padding-bottom: 0.5rem;
    }
    .ai-advisor-card {
        background-color: #f1f8f5;
        border-left: 5px solid #2e7d32;
        padding: 1.2rem;
        border-radius: 8px;
        margin-bottom: 1.2rem;
    }
    /* True 2x2 Mobile-Friendly Campus Grid */
    .campus-grid {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 12px;
        margin-bottom: 1.5rem;
    }
    .campus-card {
        background: white;
        padding: 8px;
        border-radius: 10px;
        border: 1px solid #e0e0e0;
        box-shadow: 0 2px 5px rgba(0,0,0,0.03);
        text-align: center;
        font-size: 0.8rem;
        font-weight: 600;
        color: #1b5e20;
    }
    .campus-card img {
        width: 100%;
        height: 105px;
        object-fit: cover;
        border-radius: 6px;
        margin-bottom: 6px;
    }
    .stDownloadButton > button {
        background-color: #2e7d32 !important;
        color: white !important;
        border-radius: 8px;
        border: none;
        font-weight: 600;
        padding: 0.5rem 1.2rem;
    }
    .stDownloadButton > button:hover {
        background-color: #1b5e20 !important;
    }
    </style>
""", unsafe_allow_html=True)

# Top Header Banner
st.markdown("""
    <div class="header-banner">
        <h1>🎓 Pendyn's University Checker 2027</h1>
        <p>Calculate aggregates, analyze admission chances, check subject prerequisites, and share your choices via WhatsApp.</p>
    </div>
""", unsafe_allow_html=True)

# Load Dataset
@st.cache_data
def load_data():
    return pd.read_csv("cutoffs.csv")

try:
    df = load_data()
except FileNotFoundError:
    st.error("Error: 'cutoffs.csv' file not found. Please make sure it is uploaded in your repository.")
    st.stop()

# --- TOP CAMPUS SPOTLIGHT GALLERY (2x2 Grid) ---
st.markdown("### 🏛️ Explore Top Campuses in Ghana")
st.caption("Picture yourself on campus—here is a glimpse of Ghana's premier institutions:")

st.markdown("""
    <div class="campus-grid">
        <div class="campus-card">
            <img src="https://commons.wikimedia.org/wiki/Special:FilePath/Balme_Library_of_University_of_Ghana.jpg" alt="Legon">
            University of Ghana (Legon)
        </div>
        <div class="campus-card">
            <img src="https://commons.wikimedia.org/wiki/Special:FilePath/Ashesi_Todd_%26_Ruth_Warren_Library.jpg" alt="Ashesi">
            Ashesi University
        </div>
        <div class="campus-card">
            <img src="https://commons.wikimedia.org/wiki/Special:FilePath/College_of_Engineering,_KNUST,_Kumasi,_Ghana.JPG" alt="KNUST">
            KNUST (Kumasi)
        </div>
        <div class="campus-card">
            <img src="https://commons.wikimedia.org/wiki/Special:FilePath/University_of_Cape_Coast_01.jpg" alt="UCC">
            University of Cape Coast
        </div>
    </div>
""", unsafe_allow_html=True)

st.markdown("---")

# --- SECTION 1: ENTER AGGREGATE & FILTER (Wrapped in Card) ---
st.markdown("""
    <div class="app-section">
        <h3>1️⃣ Enter Aggregate & Filter</h3>
""", unsafe_allow_html=True)

user_aggregate = st.number_input("Your Best 6 WASSCE Aggregate (6 to 36)", min_value=6, max_value=36, value=6, step=1)
search_query = st.text_input("🔍 Search Course Name (Optional)", placeholder="e.g., Computer science, Nursing, Building Technology")

col1, col2 = st.columns(2)
with col1:
    universities = ["All Universities"] + sorted(df["University"].unique().tolist())
    selected_uni = st.selectbox("Filter by University", universities)

with col2:
    categories = ["All Fields"] + sorted(df["Category"].unique().tolist())
    selected_cat = st.selectbox("Filter by Field of Study", categories)

st.markdown("</div>", unsafe_allow_html=True)

# --- FILTERING LOGIC ---
filtered_df = df.copy()

if search_query:
    keywords = search_query.strip().split()
    pattern = "|".join(keywords)
    filtered_df = filtered_df[filtered_df["Course"].str.contains(pattern, case=False, na=False)]

if selected_uni != "All Universities":
    filtered_df = filtered_df[filtered_df["University"] == selected_uni]

if selected_cat != "All Fields":
    filtered_df = filtered_df[filtered_df["Category"] == selected_cat]

qualified_df = filtered_df[user_aggregate <= filtered_df["Cutoff"]].sort_values(by=["Cutoff", "University"])

# --- SECTION 2: RESULTS & ADVISOR SUMMARY (Wrapped in Card) ---
st.markdown("""
    <div class="app-section">
        <h3>2️⃣ Your Results & AI Advisor Summary</h3>
""", unsafe_allow_html=True
