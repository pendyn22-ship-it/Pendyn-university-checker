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
    st.session_state.use_subject_calc = True
    st.session_state.check_cores = True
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
st.caption("Start with your aggregate (6 to 36) or try a sample preset, then pick a university or field:")

with st.container():
    st.markdown('<div class="section-card">', unsafe_allow_html=True)

    btn_col1, btn_col2 = st.columns(2)
    with btn_col1:
        st.button("🧪 Try Sample (Agg 14)", on_click=apply_sample_preset, use_container_width=True)
    with btn_col2:
        st.button("🔄 Reset Inputs", on_click=reset_all_inputs, use_container_width=True)

    st.markdown('<div class="spotlight-box"><span class="step-badge">STEP 1 • YOUR AGGREGATE</span></div>', unsafe_allow_html=True)
    use_subject_calc = st.checkbox("Calculate aggregate from 3 electives + 3 cores instead", key="use_subject_calc")

    if use_subject_calc:
        st.markdown("**Core Subjects:**")
        c1, c2, c3 = st.columns(3)
        with c1:
            eng_grade = st.selectbox("English", GRADE_CHOICES, key="calc_eng")
        with c2:
            math_grade = st.selectbox("Core Math", GRADE_CHOICES, key="calc_math")
        with c3:
            sci_grade = st.selectbox("Science / Social", GRADE_CHOICES, key="calc_sci")

        st.markdown("**3 Best Electives:**")
        e1, e2, e3 = st.columns(3)
        with e1:
            el1 = st.selectbox("Elective 1", GRADE_CHOICES, key="el1")
        with e2:
            el2 = st.selectbox("Elective 2", GRADE_CHOICES, key="el2")
        with e3:
            el3 = st.selectbox("Elective 3", GRADE_CHOICES, key="el3")

        core_pts = GRADE_POINTS[eng_grade] + GRADE_POINTS[math_grade] + GRADE_POINTS[sci_grade]
        elective_pts = GRADE_POINTS[el1] + GRADE_POINTS[el2] + GRADE_POINTS[el3]
        user_aggregate = core_pts + elective_pts
        st.info(f"Calculated Best-6 Aggregate: **{user_aggregate}** (Cores: {core_pts} + Electives: {elective_pts})")
    else:
        eng_grade = "C4"
        math_grade = "C4"
        sci_grade = "C4"
        user_aggregate = st.number_input(
            "Your Best 6 WASSCE Aggregate (6 to 36)",
            min_value=6,
            max_value=36,
            step=1,
            key="user_aggregate_input"
        )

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

    with st.expander("Optional: Check Core Subject Pass Grades (C6+ check)"):
        st.caption("Turn on if you want to test whether a D7, E8, or F9 in a core subject blocks degree matches.")
        check_cores = st.checkbox("Enable Core Subject Prerequisite Check", key="check_cores")
        if check_cores:
            p1, p2, p3 = st.columns(3)
            with p1:
                eng_grade = st.selectbox("English Language", GRADE_CHOICES, key="chk_eng")
            with p2:
                math_grade = st.selectbox("Core Mathematics", GRADE_CHOICES, key="chk_math")
            with p3:
                sci_grade = st.selectbox("Integrated Science / Social", GRADE_CHOICES, key="chk_sci")
            has_failed_core = any("Fail" in g for g in [eng_grade, math_grade, sci_grade])
        else:
            has_failed_core = any("Fail" in g for g in [eng_grade, math_grade, sci_grade]) if use_subject_calc else False

    st.markdown('</div>', unsafe_allow_html=True)

# --- FILTERING LOGIC ---
filtered_df = df.copy()

cleaned_query = search_query.strip()
if cleaned_query:
    keywords = cleaned_query.split()
    pattern = "|".join(keywords)
    filtered_df = filtered_df[filtered_df["Course"].str.contains(pattern, case=False, na=False)]

if selected_uni != "All Universities":
    filtered_df = filtered_df[filtered_df["University"] == selected_uni]

if selected_cat != "All Fields":
    filtered_df = filtered_df[filtered_df["Category"] == selected_cat]

if has_failed_core:
    qualified_df = pd.DataFrame(columns=df.columns)
else:
    qualified_df = filtered_df[user_aggregate <= filtered_df["Cutoff"]].sort_values(by=["Cutoff", "University"])

# --- SECTION 2: ADVISOR ANALYSIS & METRICS ---
st.markdown("### 2️⃣ Aggregate Summary & Cut-Off Comparison")

if has_failed_core:
    st.warning("⚠️ **Core Prerequisite Notice:** One or more selected core subjects is marked D7, E8, or F9. Most degree programs require C6 or better in core subjects.")

unique_unis = qualified_df["University"].nunique() if not qualified_df.empty else 0
top_fields = ", ".join(qualified_df["Category"].value_counts().head(3).index.tolist()) if not qualified_df.empty else "N/A"

with st.container():
    st.markdown('<div class="ai-advisor-card">', unsafe_allow_html=True)
    st.markdown(f"<h4 style='margin-top:0; color:#1b5e20;'>💬 Summary for Aggregate {user_aggregate}</h4>", unsafe_allow_html=True)
    if has_failed_core:
        st.write("Qualified programs are hidden while a core grade below C6 is selected.")
    else:
        st.write(
            f"With **Aggregate {user_aggregate}**, you match **{len(qualified_df)}** listed program(s) across "
            f"**{unique_unis}** institution(s) under your current filters. Cut-off scores can shift each admission cycle."
        )
        st.markdown("🏛️ **Matched Institutions (up to 5):**")
        if not qualified_df.empty:
            uni_summary_list = qualified_df[["University", "Cutoff"]].drop_duplicates().head(5)
            for _, row in uni_summary_list.iterrows():
                st.markdown(f"- **{row['University']}** (Cut-off: ≤ {row['Cutoff']})")
        else:
            st.write("No programs match your current aggregate and filter selection.")

        st.markdown(f"📂 **Top Categories in Matches:** {top_fields}")
    st.markdown('</div>', unsafe_allow_html=True)

# Metrics Row
st.markdown(
    f'<div class="metric-container">'
    f'<div class="metric-box"><p>🎯 Aggregate</p><h3>{user_aggregate}</h3></div>'
    f'<div class="metric-box"><p>✅ Matched Programs</p><h3>{len(qualified_df)}</h3></div>'
    f'<div class="metric-box"><p>⭐ Saved Wishlist</p><h3>{len(st.session_state.wishlist)}</h3></div>'
    f'</div>',
    unsafe_allow_html=True
)

# --- SECTION 3: QUALIFIED UNIVERSITY CARDS (TRUE 2x2 MOBILE GRID) ---
st.markdown(f"### 3️⃣ Matched University Programs ({len(qualified_df)})")
st.caption("Comparison shows how many aggregate points of buffer you have relative to each listed cut-off:")

with st.container():
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    if not qualified_df.empty:
        top_n = 12
        display_df = qualified_df.head(top_n).reset_index(drop=True)

        cards_html = '<div class="course-grid">'
        course_options = []

        for i, row in display_df.iterrows():
            buffer_pts = int(row["Cutoff"]) - int(user_aggregate)
            if buffer_pts >= 3:
                status_label = f"🟢 {buffer_pts} pts buffer"
            elif buffer_pts >= 1:
                status_label = f"🟡 {buffer_pts} pt buffer"
            else:
                status_label = "🟠 At cut-off (0 buffer)"

            c_id = f"{row['University']} — {row['Course']} (Cut-off: {row['Cutoff']})"
            course_options.append(c_id)

            cards_html += (
                '<div class="course-sketch-card">'
                '<div>'
                f'<div class="course-uni">🏛️ {row["University"]}</div>'
                f'<div class="course-title">{row["Course"]}</div>'
                '</div>'
                '<div>'
                f'<div class="course-meta">Cut-off: ≤ {row["Cutoff"]} • {row["Category"]}</div>'
                f'<div class="course-status">{status_label}</div>'
                '</div>'
                '</div>'
            )
        cards_html += '</div>'
        st.markdown(cards_html, unsafe_allow_html=True)

        selected_to_save = st.multiselect(
            "⭐ Select programs from the cards above to save to your Wishlist:",
            options=course_options,
            default=[c for c in st.session_state.wishlist if c in course_options]
        )

        added_any = False
        for item in selected_to_save:
            if item not in st.session_state.wishlist:
                st.session_state.wishlist.append(item)
                added_any = True
        if added_any:
            st.rerun()

        if len(qualified_df) > top_n:
            with st.expander(f"📂 View remaining {len(qualified_df) - top_n} matched programs..."):
                for idx, row in qualified_df.iloc[top_n:].iterrows():
                    buffer_pts = int(row["Cutoff"]) - int(user_aggregate)
                    cb = f"🟢 {buffer_pts} pts buffer" if buffer_pts >= 3 else (f"🟡 {buffer_pts} pt buffer" if buffer_pts >= 1 else "🟠 At cut-off")
                    c_id = f"{row['University']} — {row['Course']} ({cb}, Cut-off: {row['Cutoff']})"
                    st.markdown(f"- {c_id}")
                    if c_id not in st.session_state.wishlist:
                        if st.button("➕ Save", key=f"save_rem_{idx}"):
                            st.session_state.wishlist.append(c_id)
                            st.rerun()
                    else:
                        st.text("⭐ Saved")

        st.markdown("---")
        csv_export = qualified_df[["University", "Course", "Category", "Cutoff"]].to_csv(index=False).encode("utf-8")
        st.download_button(
            label="📥 Download Matched Programs (CSV)",
            data=csv_export,
            file_name=f"Pendyn_Matched_Programs_Agg_{user_aggregate}.csv",
            mime="text/csv"
        )
    else:
        st.info("No programs match your current aggregate, core grades, or filters.")
    st.markdown('</div>', unsafe_allow_html=True)

# --- SECTION 4: SAVED WISHLIST & TOP 3 CHOICE SHARE ---
st.markdown("### 4️⃣ Your Saved Wishlist & Top 3 Choices")
st.caption("Review saved programs and share your list via WhatsApp:")

with st.container():
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.markdown("#### ⭐ Bookmarked Wishlist")
    if st.session_state.wishlist:
        for i, item in enumerate(st.session_state.wishlist):
            col_item, col_del = st.columns([4, 1])
            with col_item:
                st.markdown(f"**{i+1}.** {item}")
            with col_del:
                if st.button("🗑️", key=f"del_{i}"):
                    st.session_state.wishlist.pop(i)
                    st.rerun()

        wishlist_text = "%0A".join([f"{i+1}. {item}" for i, item in enumerate(st.session_state.wishlist)])
        whatsapp_wish_url = f"https://api.whatsapp.com/send?text=My%20Saved%20University%20Wishlist%20(Aggregate%20{user_aggregate}):%0A{wishlist_text}"

        st.markdown(
            f'<a href="{whatsapp_wish_url}" target="_blank">'
            '<button style="background-color:#25D366; color:white; padding:10px 20px; border:none; border-radius:8px; font-weight:bold; cursor:pointer; font-size:0.95rem; margin-top:8px; margin-bottom:15px;">'
            '💬 Share Wishlist via WhatsApp</button></a>',
            unsafe_allow_html=True
        )
    else:
        st.info("Your wishlist is empty. Use the selector below the cards above to bookmark programs.")

    st.markdown("---")
    st.markdown("#### 🏆 First 3 Matched Programs")
    if not qualified_df.empty:
        top_choices = qualified_df.head(3)
        for i, row in top_choices.reset_index(drop=True).iterrows():
            st.markdown(f"**{i+1}.** {row['University']} — {row['Course']} (Cut-off: {row['Cutoff']})")

        courses_text = "%0A".join([f"{i+1}. {row['University']} - {row['Course']}" for i, row in top_choices.reset_index(drop=True).iterrows()])
        whatsapp_url = f"https://api.whatsapp.com/send?text=First%203%20Matched%20Programs%20(Aggregate%20{user_aggregate}):%0A{courses_text}"

        st.markdown(
            f'<a href="{whatsapp_url}" target="_blank">'
            '<button style="background-color:#25D366; color:white; padding:10px 20px; border:none; border-radius:8px; font-weight:bold; cursor:pointer; font-size:0.95rem; margin-top:8px;">'
            '💬 Share Top 3 via WhatsApp</button></a>',
            unsafe_allow_html=True
        )
    else:
        st.info("Matched programs will appear here once criteria are met.")
    st.markdown('</div>', unsafe_allow_html=True)

# --- SECTION 5: CAMPUS ACCOMMODATION OVERVIEW ---
st.markdown("### 5️⃣ Campus Hall & Accommodation Overview")
st.caption("Common halls and student housing areas near major universities:")

with st.container():
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    hostel_uni = st.selectbox("Select Institution:", [
        "University of Ghana (Legon)",
        "KNUST (Kumasi)",
        "University of Cape Coast (UCC)",
        "Ashesi University"
    ], key="hostel_select")

    hostels_data = {
        "University of Ghana (Legon)": [
            {"name": "Traditional Halls (Legon, Akuafo, Sarbah, Commonwealth, Volta)", "type": "On-Campus Traditional"},
            {"name": "Hostel Options (Pentagon, Evandy, Bani, TF)", "type": "Campus / Nearby"}
        ],
        "KNUST (Kumasi)": [
            {"name": "Traditional Halls (Katanga, Conti, Republic, Independence, Queens, Africa)", "type": "On-Campus Traditional"},
            {"name": "Ayeduase & Kotei Student Hostels", "type": "Nearby Off-Campus"}
        ],
        "University of Cape Coast (UCC)": [
            {"name": "Traditional Halls (Casford, Atlantic, Oguaa, Adehye, Valco)", "type": "On-Campus Traditional"},
            {"name": "Amamoma & Science Student Hostels", "type": "Nearby Off-Campus"}
        ],
        "Ashesi University": [
            {"name": "On-Campus Residential Housing (Dufie, Sisulu, Wangari Maathai)", "type": "On-Campus Residential"},
            {"name": "Berekuso Student Hostels", "type": "Nearby Off-Campus"}
        ]
    }

    for h in hostels_data[hostel_uni]:
        st.markdown(
            f'<div class="info-box">'
            f'<h4 style="margin:0; color:#1b5e20;">🏠 {h["name"]}</h4>'
            f'<p style="margin:4px 0 0 0; font-size:0.85rem;"><b>Type:</b> {h["type"]}</p>'
            f'</div>',
            unsafe_allow_html=True
        )
    st.markdown('</div>', unsafe_allow_html=True)

# --- SECTION 6: SCHOLARSHIPS & FINANCIAL AID ---
st.markdown("### 6️⃣ Scholarships & Financial Aid Programs")
st.caption("Official scholarship and financial aid portals for Ghanaian students:")

with st.container():
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    scholarships = [
        {
            "title": "🇬🇭 GETFund Undergraduate Scholarship",
            "coverage": "Tuition & Academic Facility Fees (per program guidelines)",
            "eligibility": "Ghanaian students admitted into accredited tertiary institutions meeting program criteria.",
            "portal": "scholarships.getfund.gov.gh"
        },
        {
            "title": "🌍 Mastercard Foundation Scholars Program",
            "coverage": "Academic & Residential Support (per partner university terms)",
            "eligibility": "Applicants meeting partner university and program requirements.",
            "portal": "Partner university financial aid portals"
        },
        {
            "title": "🛢️ GNPC Foundation Scholarship",
            "coverage": "Academic Support (per scheme guidelines)",
            "eligibility": "Ghanaian students in eligible programs at accredited institutions.",
            "portal": "gnpcfoundation.org"
        },
        {
            "title": "🎓 MTN Ghana Foundation Scholarship",
            "coverage": "Academic Support (per foundation guidelines)",
            "eligibility": "Ghanaian students admitted to accredited public tertiary institutions meeting criteria.",
            "portal": "mtn.com.gh/foundation"
        }
    ]

    for s in scholarships:
        st.markdown(
            f'<div class="info-box">'
            f'<h4 style="margin:0; color:#1b5e20;">{s["title"]}</h4>'
            f'<p style="margin:4px 0; font-size:0.85rem;"><b>Support:</b> {s["coverage"]}</p>'
            f'<p style="margin:4px 0; font-size:0.85rem;"><b>Eligibility:</b> {s["eligibility"]}</p>'
            f'<p style="margin:0; font-size:0.8rem; color:#555;"><b>Official Portal:</b> {s["portal"]}</p>'
            f'</div>',
            unsafe_allow_html=True
        )
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("---")
st.markdown("<p style='text-align: center; color: gray; font-size: 0.8rem;'>Built by Pendyn • Always confirm final cut-offs with official university admission notices.</p>", unsafe_allow_html=True)
