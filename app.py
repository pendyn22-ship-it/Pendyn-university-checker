import streamlit as st
import pandas as pd

# Page Configuration
st.set_page_config(page_title="Pendyn's University Checker 2027", page_icon="🎓", layout="centered")

GRADE_CHOICES = ["A1", "B2", "B3", "C4", "C5", "C6", "D7 (Fail)", "E8 (Fail)", "F9 (Fail)"]
GRADE_POINTS = {
    "A1": 1,
    "B2": 2,
    "B3": 3,
    "C4": 4,
    "C5": 5,
    "C6": 6,
    "D7 (Fail)": 7,
    "E8 (Fail)": 8,
    "F9 (Fail)": 9,
}

# Initialize Session State
if "wishlist" not in st.session_state:
    st.session_state.wishlist = []
if "user_aggregate_input" not in st.session_state:
    st.session_state.user_aggregate_input = 6
if "search_query_input" not in st.session_state:
    st.session_state.search_query_input = ""
if "selected_uni_input" not in st.session_state:
    st.session_state.selected_uni_input = "All Universities"
if "selected_cat_input" not in st.session_state:
    st.session_state.selected_cat_input = "All Fields"
if "use_subject_calc" not in st.session_state:
    st.session_state.use_subject_calc = False
if "check_cores" not in st.session_state:
    st.session_state.check_cores = False


def apply_sample_preset():
    st.session_state.use_subject_calc = False
    st.session_state.check_cores = False
    st.session_state.calc_eng = "B2"
    st.session_state.calc_math = "B3"
    st.session_state.calc_sci = "B3"
    st.session_state.el1 = "B2"
    st.session_state.el2 = "B3"
    st.session_state.el3 = "C4"
    st.session_state.chk_eng = "B2"
    st.session_state.chk_math = "B3"
    st.session_state.chk_sci = "B3"
    st.session_state.user_aggregate_input = 14
    st.session_state.search_query_input = ""
    st.session_state.selected_uni_input = "All Universities"
    st.session_state.selected_cat_input = "All Fields"


def reset_all_inputs():
    st.session_state.use_subject_calc = False
    st.session_state.check_cores = False
    st.session_state.calc_eng = "C4"
    st.session_state.calc_math = "C4"
    st.session_state.calc_sci = "C4"
    st.session_state.el1 = "C4"
    st.session_state.el2 = "C4"
    st.session_state.el3 = "C4"
    st.session_state.chk_eng = "C4"
    st.session_state.chk_math = "C4"
    st.session_state.chk_sci = "C4"
    st.session_state.user_aggregate_input = 6
    st.session_state.search_query_input = ""
    st.session_state.selected_uni_input = "All Universities"
    st.session_state.selected_cat_input = "All Fields"


# Custom CSS for Profile Header Style & True Mobile 2x2 Grids
st.markdown("""
    <style>
    .main {
        background-color: #f8f9fa;
    }
    .profile-header-container {
        position: relative;
        margin-bottom: 2.5rem;
    }
    .profile-banner {
        width: 100%;
        height: 140px;
        background: linear-gradient(135deg, rgba(27, 94, 32, 0.75) 0%, rgba(46, 125, 50, 0.75) 100%),
                    url('https://commons.wikimedia.org/wiki/Special:FilePath/Balme_Library_of_University_of_Ghana.jpg');
        background-size: cover;
        background-position: center;
        border-radius: 12px;
        box-shadow: 0 3px 8px rgba(0,0,0,0.1);
    }
    .profile-avatar-wrapper {
        display: flex;
        justify-content: center;
        margin-top: -45px;
    }
    .profile-avatar {
        width: 90px;
        height: 90px;
        border-radius: 50%;
        border: 4px solid white;
        object-fit: cover;
        box-shadow: 0 4px 10px rgba(0,0,0,0.15);
        background-color: white;
    }
    .profile-info {
        text-align: center;
        margin-top: 8px;
    }
    .profile-title {
        font-size: 1.25rem;
        font-weight: 800;
        color: #1b5e20;
        margin: 0;
    }
    .profile-handle {
        font-size: 0.82rem;
        color: #666;
        margin-bottom: 6px;
    }
    .profile-bio {
        font-size: 0.82rem;
        color: #444;
        max-width: 400px;
        margin: 0 auto;
        line-height: 1.3;
    }
    .ai-advisor-card {
        background-color: #f1f8f5;
        border-left: 5px solid #2e7d32;
        padding: 1.2rem;
        border-radius: 8px;
        margin-bottom: 1.2rem;
        box-shadow: 0 2px 5px rgba(0,0,0,0.02);
    }
    .section-card {
        background-color: #ffffff;
        border: 1px solid #e0e0e0;
        border-radius: 12px;
        padding: 1.2rem;
        margin-bottom: 1.5rem;
        box-shadow: 0 2px 6px rgba(0,0,0,0.03);
    }
    .spotlight-box {
        background-color: #f1f8f5;
        border: 1.5px solid #a5d6a7;
        border-radius: 10px;
        padding: 0.9rem 1rem;
        margin-bottom: 1rem;
    }
    .step-badge {
        display: inline-block;
        background-color: #1b5e20;
        color: #ffffff;
        font-size: 0.72rem;
        font-weight: 700;
        padding: 2px 8px;
        border-radius: 999px;
        margin-bottom: 6px;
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
    .info-box {
        background-color: #f9f9f9;
        border: 1px solid #e0e0e0;
        border-radius: 8px;
        padding: 1rem;
        margin-bottom: 0.8rem;
    }
    .metric-container {
        display: flex;
        gap: 10px;
        margin-bottom: 1.2rem;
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
    .course-grid {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 10px;
        margin-bottom: 1rem;
    }
    .course-sketch-card {
        background: #ffffff;
        border: 1.5px solid #c8e6c9;
        border-top: 4px solid #2e7d32;
        padding: 10px;
        border-radius: 10px;
        box-shadow: 0 2px 5px rgba(0,0,0,0.04);
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        min-height: 110px;
    }
    .course-uni {
        color: #1b5e20;
        font-size: 0.78rem;
        font-weight: 700;
        margin-bottom: 4px;
    }
    .course-title {
        font-size: 0.75rem;
        font-weight: 600;
        color: #222;
        margin-bottom: 6px;
        line-height: 1.2;
    }
    .course-meta {
        font-size: 0.68rem;
        color: #666;
        margin-bottom: 2px;
    }
    .course-status {
        font-size: 0.7rem;
        font-weight: 700;
        color: #2e7d32;
    }
    </style>
""", unsafe_allow_html=True)

# --- PROFILE HEADER ---
st.markdown("""
    <div class="profile-header-container">
        <div class="profile-banner"></div>
        <div class="profile-avatar-wrapper">
            <img class="profile-avatar" src="https://commons.wikimedia.org/wiki/Special:FilePath/College_of_Engineering,_KNUST,_Kumasi,_Ghana.JPG" alt="Avatar">
        </div>
        <div class="profile-info">
            <h2 class="profile-title">🎓 Pendyn's University Checker</h2>
            <div class="profile-handle">@pendyn.2027 • Official Admissions Hub</div>
            <p class="profile-bio">Your companion for checking WASSCE aggregates, exploring Ghanaian university campuses, and reviewing 2027 program cut-offs! 🇬🇭✨</p>
        </div>
    </div>
""", unsafe_allow_html=True)

# 2027 Admission Notification Banner
st.markdown(
    '<div class="deadline-card">'
    '<b>📅 2027 Admissions Tracker:</b> Keep your core grades, electives, and target cut-offs ready. Always verify official admission announcements directly with each university.'
    '</div>',
    unsafe_allow_html=True
)

# Load Dataset
@st.cache_data
def load_data():
    return pd.read_csv("cutoffs.csv")

try:
    df = load_data()
except FileNotFoundError:
    st.error("Error: 'cutoffs.csv' file not found. Please make sure it is uploaded in your repository.")
    st.stop()

required_cols = {"University", "Course", "Category", "Cutoff"}
if not required_cols.issubset(set(df.columns)):
    st.error(f"Dataset missing required columns. Expected: {sorted(required_cols)}")
    st.stop()

# --- TOP CAMPUS GALLERY (2x2 Grid) ---
st.markdown("### 🏛️ Explore Campus Photos & Vibes")
st.caption("Snapshots of major Ghanaian universities:")

st.markdown(
    '<div class="campus-grid">'
    '<div class="campus-card"><img src="https://commons.wikimedia.org/wiki/Special:FilePath/Balme_Library_of_University_of_Ghana.jpg" alt="Legon">University of Ghana (Legon)</div>'
    '<div class="campus-card"><img src="https://commons.wikimedia.org/wiki/Special:FilePath/Ashesi_Todd_%26_Ruth_Warren_Library.jpg" alt="Ashesi">Ashesi University</div>'
    '<div class="campus-card"><img src="https://commons.wikimedia.org/wiki/Special:FilePath/College_of_Engineering,_KNUST,_Kumasi,_Ghana.JPG" alt="KNUST">KNUST (Kumasi)</div>'
    '<div class="campus-card"><img src="https://commons.wikimedia.org/wiki/Special:FilePath/University_of_Cape_Coast_01.jpg" alt="UCC">University of Cape Coast</div>'
    '</div>',
    unsafe_allow_html=True
)

st.markdown("---")

# --- SECTION 1: START WITH AGGREGATE & UNIVERSITY ---
st.markdown("### 1️⃣ Enter Aggregate & Choose University")

with st.container():
    st.markdown('<div class="section-card">', unsafe_allow_html=True)

    btn_col1, btn_col2 = st.columns(2)
    with btn_col1:
        st.button("🧪 Try Sample (Agg 14)", on_click=apply_sample_preset, use_container_width=True)
    with btn_col2:
        st.button("🔄 Reset Inputs", on_click=reset_all_inputs, use_container_width=True)

    st.markdown('<div class="spotlight-box"><span class="step-badge">STEP 1 • AGGREGATE (6–36)</span></div>', unsafe_allow_html=True)
    user_aggregate = st.number_input(
        "Your Best 6 WASSCE Aggregate",
        min_value=6,
        max_value=36,
        step=1,
        key="user_aggregate_input"
    )

    with st.expander("Optional: Calculate aggregate from 3 cores + 3 electives"):
        use_subject_calc = st.checkbox("Use subject grades to set aggregate", key="use_subject_calc")
        c1, c2, c3 = st.columns(3)
        with c1:
            eng_grade = st.selectbox("English", GRADE_CHOICES, key="calc_eng")
        with c2:
            math_grade = st.selectbox("Core Math", GRADE_CHOICES, key="calc_math")
        with c3:
            sci_grade = st.selectbox("Science / Social", GRADE_CHOICES, key="calc_sci")

        e1, e2, e3 = st.columns(3)
        with e1:
            el1 = st.selectbox("Elective 1", GRADE_CHOICES, key="el1")
        with e2:
            el2 = st.selectbox("Elective 2", GRADE_CHOICES, key="el2")
        with e3:
            el3 = st.selectbox("Elective 3", GRADE_CHOICES, key="el3")

        if use_subject_calc:
            core_pts = GRADE_POINTS[eng_grade] + GRADE_POINTS[math_grade] + GRADE_POINTS[sci_grade]
            elective_pts = GRADE_POINTS[el1] + GRADE_POINTS[el2] + GRADE_POINTS[el3]
            calc_agg = core_pts + elective_pts
            st.caption(f"Subject total: {calc_agg} (Cores: {core_pts} + Electives: {elective_pts})")
            if st.button("Apply Calculated Aggregate", key="apply_calc_agg"):
                st.session_state.user_aggregate_input = calc_agg
                st.rerun()

    st.markdown("---")

    st.markdown('<div class="spotlight-box"><span class="step-badge">STEP 2 • UNIVERSITY & COURSE</span></div>', unsafe_allow_html=True)
    universities = ["All Universities"] + sorted(df["University"].dropna().unique().tolist())
    categories = ["All Fields"] + sorted(df["Category"].dropna().unique().tolist())

    if st.session_state.selected_uni_input not in universities:
        st.session_state.selected_uni_input = "All Universities"
    if st.session_state.selected_cat_input not in categories:
        st.session_state.selected_cat_input = "All Fields"

    col1, col2 = st.columns(2)
    with col1:
        selected_uni = st.selectbox("Select University", universities, key="selected_uni_input")
    with col2:
        selected_cat = st.selectbox("Select Field of Study", categories, key="selected_cat_input")

    search_query = st.text_input(
        "🔍 Search Course Name (Optional)",
        placeholder="e.g., Computer science, Nursing, Building Technology",
        key="search_query_input"
    )

    with st.expander("Optional
