import streamlit as st
import pandas as pd

# Page Configuration
st.set_page_config(page_title="Pendyn's University Checker 2027", page_icon="🎓", layout="centered")

# Custom CSS for your exact green styling and cards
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
    .filter-card {
        background-color: #ffffff;
        padding: 1.2rem;
        border-radius: 12px;
        border: 1px solid #e0e0e0;
        box-shadow: 0 2px 6px rgba(0, 0, 0, 0.03);
        margin-bottom: 1.2rem;
    }
    .ai-advisor-card {
        background-color: #f1f8f5;
        border-left: 5px solid #2e7d32;
        padding: 1.2rem;
        border-radius: 8px;
        margin-bottom: 1.2rem;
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

# --- TOP CAMPUS SPOTLIGHT GALLERY ---
st.markdown("### 🏛️ Explore Top Campuses in Ghana")
st.caption("Picture yourself on campus—here is a glimpse of Ghana's premier institutions:")

col1, col2 = st.columns(2)
with col1:
    st.image("https://commons.wikimedia.org/wiki/Special:FilePath/Balme_Library_of_University_of_Ghana.jpg", caption="University of Ghana (Legon)", width="stretch")
    st.image("https://commons.wikimedia.org/wiki/Special:FilePath/Ashesi_Todd_%26_Ruth_Warren_Library.jpg", caption="Ashesi University (Berekuso)", width="stretch")

with col2:
    st.image("https://commons.wikimedia.org/wiki/Special:FilePath/College_of_Engineering,_KNUST,_Kumasi,_Ghana.JPG", caption="KNUST (Kumasi)", width="stretch")
    st.image("https://commons.wikimedia.org/wiki/Special:FilePath/University_of_Cape_Coast_01.jpg", caption="University of Cape Coast (UCC)", width="stretch")

st.markdown("---")

# --- SECTION 1: ENTER AGGREGATE & FILTER ---
st.markdown("### 1️⃣ Enter Aggregate & Filter")

with st.container():
    st.markdown('<div class="filter-card">', unsafe_allow_html=True)
    
    user_aggregate = st.number_input("Your Best 6 WASSCE Aggregate (6 to 36)", min_value=6, max_value=36, value=6, step=1)
    
    search_query = st.text_input("🔍 Search Course Name (Optional)", placeholder="e.g., Computer science, Nursing, Building Technology")

    col1, col2 = st.columns(2)
    with col1:
        universities = ["All Universities"] + sorted(df["University"].unique().tolist())
        selected_uni = st.selectbox("Filter by University", universities)

    with col2:
        categories = ["All Fields"] + sorted(df["Category"].unique().tolist())
        selected_cat = st.selectbox("Filter by Field of Study", categories)
        
    st.markdown('</div>', unsafe_allow_html=True)

# --- FILTERING LOGIC ---
filtered_df = df.copy()

# Multi-keyword flexible search (OR logic)
if search_query:
    keywords = search_query.strip().split()
    pattern = "|".join(keywords)
    filtered_df = filtered_df[filtered_df["Course"].str.contains(pattern, case=False, na=False)]

if selected_uni != "All Universities":
    filtered_df =
