import streamlit as st
import pandas as pd

# Page Configuration
st.set_page_config(page_title="Pendyn's University Checker 2027", page_icon="🎓", layout="centered")

# Custom CSS for Modern Card UI & Green Branding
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
        font-size: 1.6rem;
    }
    .header-banner p {
        color: #e8f5e9;
        margin: 0;
        font-size: 0.85rem;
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
        box-shadow: 0 2px 5px rgba(0,0,0,0.02);
    }
    .deadline-card {
        background-color: #fff8e1;
        border-left: 5px solid #f57f17;
        padding: 1rem;
        border-radius: 8px;
        margin-bottom: 1.2rem;
        font-size: 0.85rem;
        color: #5d4037;
    }
    .metric-container {
        display: flex;
        gap: 10px;
        margin-bottom: 1rem;
    }
    .metric-box {
        flex: 1;
        background: #ffffff;
        padding: 10px;
        border-radius: 10px;
        border: 1px solid #e0e0e0;
        text-align: center;
        box-shadow: 0 2px 4px rgba(0,0,0,0.02);
    }
    .metric-box h3 {
        margin: 0;
        color: #2e7d32;
        font-size: 1.3rem;
    }
    .metric-box p {
        margin: 0;
        color: #666;
        font-size: 0.75rem;
        text-transform: uppercase;
        font-weight: 600;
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
    /* True 2x2 Mobile-Friendly Campus Grid */
    .campus-grid {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 10px;
        margin-bottom: 1.2rem;
    }
    .campus-card {
        background: white;
        padding: 6px;
        border-radius: 10px;
        border: 1px solid #e0e0e0;
        box-shadow: 0 2px 5px rgba(0,0,0,0.03);
        text-align: center;
        font-size: 0.75rem;
        font-weight: 600;
        color: #1b5e20;
    }
    .campus-card img {
        width: 100%;
        height: 95px;
        object-fit: cover;
        border-radius: 6px;
        margin-bottom: 4px;
    }
    </style>
""", unsafe_allow_html=True)

# Top Header Banner
st.markdown("""
    <div class="header-banner">
        <h1>🎓 Pendyn's University Checker 2027</h1>
        <p>Calculate aggregates, check prerequisites, analyze admission chances, and share your choices via WhatsApp.</p>
    </div>
""", unsafe_allow_html=True)

# 2027 Admission Countdown / Notification Banner
st.markdown("""
    <div class="deadline-card">
        <b>📅 2027 Admissions Tracker:</b> WASSCE results window open. University portals expected to open for 2027/2028 admissions soon. Keep your grades and prerequisites ready!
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

# --- TOP CAMPUS SPOTLIGHT GALLERY (Forced 2x2 Grid) ---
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

# --- SECTION 1: ENTER AGGREGATE, PREREQUISITES & FILTER ---
st.markdown("### 1️⃣ Enter Aggregate, Core Grades & Filter")

with st.container():
    st.markdown('<div class="filter-card">', unsafe_allow_html=True)
    
    user_aggregate = st.number_input("Your Best 6 WASSCE Aggregate (6 to 36)", min_value=6, max_value=36, value=6, step=1)
    
    st.markdown("---")
    st.markdown("**Core Subject Prerequisite Check (Max grade required is usually C6):**")
    c1, c2, c3 = st.columns(3)
    with c1:
        eng_grade = st.selectbox("English Language", ["A1", "B2", "B3", "C6", "D7 (Fail)", "E8 (Fail)", "F9 (Fail)"])
    with c2:
        math_grade = st.selectbox("Core Mathematics", ["A1", "B2", "B3", "C6", "D7 (Fail)", "E8 (Fail)", "F9 (Fail)"])
    with c3:
        sci_grade = st.selectbox("Science / Social", ["A1", "B2", "B3", "C6", "D7 (Fail)", "E8 (Fail)", "F9 (Fail)"])

    # Check if user failed any core subject (D7, E8, F9)
    has_failed_core = any("Fail" in g for g in [eng_grade, math_grade, sci_grade])

    st.markdown("---")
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

if search_query:
    keywords = search_query.strip().split()
    pattern = "|".join(keywords)
    filtered_df = filtered_df[filtered_df["Course"].str.contains(pattern, case=False, na=False)]

if selected_uni != "All Universities":
    filtered_df = filtered_df[filtered_df["University"] == selected_uni]

if selected_cat != "All Fields":
    filtered_df = filtered_df[filtered_df["Category"] == selected_cat]

if has_failed_core:
    qualified_df = pd.DataFrame(columns=df.columns) # Blocked due to core failure
else:
    qualified_df = filtered_df[user_aggregate <= filtered_df["Cutoff"]].sort_values(by=["Cutoff", "University"])

# --- SECTION 2: YOUR RESULTS & AI ADVISOR SUMMARY ---
st.markdown("### 2️⃣ Your Results & AI Advisor Summary")

if has_failed_core:
    st.error("⚠️ **Prerequisite Alert:** You selected a grade of D7, E8, or F9 in one of your core subjects. Ghanaian universities require at least a **C6** in English, Core Mathematics, and Integrated Science/Social Studies for degree admissions.")

unique_unis = qualified_df['University'].nunique() if not qualified_df.empty else 0
top_fields = ", ".join(qualified_df['Category'].value_counts().head(3).index.tolist()) if not qualified_df.empty else "N/A"

with st.container():
    st.markdown('<div class="ai-advisor-card">', unsafe_allow_html=True)
    st.markdown(f"<h4 style='margin-top:0; color:#1b5e20;'>💬 AI Advisor Analysis for Aggregate {user_aggregate}</h4>", unsafe_allow_html=True)
    if has_failed_core:
        st.write("Because of core subject prerequisite constraints, your qualified course list is currently restricted until core grades meet university standards (C6 or better).")
    else:
        st.write(f"Based on your **Aggregate {user_aggregate}**, you qualify for **{len(qualified_df)}** programme(s) across **{unique_unis}** different institution(s) in your current search!")
        
        st.markdown("🏛️ **Top 5 Matched Institutions:**")
        if not qualified_df.empty:
            uni_summary_list = qualified_df[["University", "Cutoff"]].drop_duplicates().head(5)
            for _, row in uni_summary_list.iterrows():
                st.markdown(f"- **{row['University']}** (Cut-off: ≤ {row['Cutoff']})")
        else:
            st.write("No matching institutions found for this specific filter.")
            
        st.markdown(f"📂 **Top Fields:** {top_fields}")
    st.markdown('</div>', unsafe_allow_html=True)

# Modern Styled Metrics Row
st.markdown(f"""
    <div class="metric-container">
        <div class="metric-box">
            <p>🎯 Your Aggregate</p>
            <h3>{user_aggregate}</h3>
        </div>
        <div class="metric-box">
            <p>✅ Qualified Courses</p>
            <h3>{len(qualified_df)}</h3>
        </div>
    </div>
""", unsafe_allow_html=True)

# Inner Tabs
tab1, tab2 = st.tabs(["✅ Qualified Cards (" + str(len(qualified_df)) + ")", "🏆 Top 3 Choices & Share"])

with tab1:
    st.markdown("Tap any course below to check admission chances:")
    
    if not qualified_df.empty:
        for idx, row in qualified_df.iterrows():
            diff = row['Cutoff'] - user_aggregate
            if diff >= 3:
                chance_badge = "🟢 **Safe Zone** (Your aggregate is well below the cut-off)"
            elif diff >= 0:
                chance_badge = "🟡 **Competitive Zone** (You match the target cut-off)"
            else:
                chance_badge = "🔴 **Reach Zone**"

            with st.expander(f"🏛️ {row['University']} — {row['Course']} (Cut-off: {row['Cutoff']})"):
                st.write(f"**Field of Study:** {row['Category']}")
                st.write(f"**Your Aggregate:** {user_aggregate} (Eligible requirement: ≤ {row['Cutoff']})")
                st.markdown(f"**Admission Outlook:** {chance_badge}")
                st.success("Core prerequisites verified successfully!")
        
        st.markdown("---")
        csv_export = qualified_df[["University", "Course", "Category", "Cutoff"]].to_csv(index=False).encode("utf-8")
        st.download_button(
            label="📥 Download Qualified Courses (CSV)",
            data=csv_export,
            file_name=f"Pendyn_Qualified_Courses_Agg_{user_aggregate}.csv",
            mime="text/csv"
        )
    else:
        st.warning("No courses match your criteria or core subject prerequisites.")

with tab2:
    st.markdown("### 🏆 Your Top 3 Selection & WhatsApp Share")
    st.markdown("Select and lock in your top choices to share with parents or advisors:")
    
    if not qualified_df.empty:
        top_choices = qualified_df.head(3)
        for i, row in top_choices.reset_index(drop=True).iterrows():
            st.markdown(f"**Choice {i+1}:** {row['University']} — {row['Course']} (Cut-off: {row['Cutoff']})")
        
        courses_text = "%0A".join([f"{i+1}. {row['University']} - {row['Course']}" for i, row in top_choices.reset_index(drop=True).iterrows()])
        whatsapp_url = f"https://api.whatsapp.com/send?text=Hi!%20Here%20are%20my%20Top%203%20University%20Choices%20for%20WASSCE%20Aggregate%20{user_aggregate}:%0A{courses_text}"
        
        st.markdown(f"""
            <a href="{whatsapp_url}" target="_blank">
                <button style="background-color:#25D366; color:white; padding:10px 20px; border:none; border-radius:8px; font-weight:bold; cursor:pointer; font-size:1rem; margin-top:10px;">
                    💬 Share Top Choices via WhatsApp
                </button>
            </a>
        """, unsafe_allow_html=True)
    else:
        st.info("Unlock qualified courses above to generate your Top 3 choices.")

st.markdown("---")
st.markdown("<p style='text-align: center; color: gray; font-size: 0.8rem;'>Built by Pendyn • Always verify final cut-offs against official 2027 university admission brochures.</p>", unsafe_allow_html=True)
