import streamlit as st
import pandas as pd

# Page Configuration
st.set_page_config(page_title="Pendyn's University Checker 2027", page_icon="🎓", layout="centered")

# Initialize Session State for Saved Wishlist
if "wishlist" not in st.session_state:
    st.session_state.wishlist = []

# Custom CSS for Profile Header Style & True Mobile 2x2 Grids
st.markdown("""
    <style>
    .main {
        background-color: #f8f9fa;
    }
    /* TikTok / Instagram Style Profile Header */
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

# --- TIKTOK / SOCIAL STYLE PROFILE HEADER AT THE VERY TOP ---
st.markdown("""
    <div class="profile-header-container">
        <div class="profile-banner"></div>
        <div class="profile-avatar-wrapper">
            <img class="profile-avatar" src="https://commons.wikimedia.org/wiki/Special:FilePath/College_of_Engineering,_KNUST,_Kumasi,_Ghana.JPG" alt="Avatar">
        </div>
        <div class="profile-info">
            <h2 class="profile-title">🎓 Pendyn's University Checker</h2>
            <div class="profile-handle">@pendyn.2027 • Official Admissions Hub</div>
            <p class="profile-bio">Your ultimate companion for calculating WASSCE aggregates, exploring top university campuses, and securing your 2027 admission! 🇬🇭✨</p>
        </div>
    </div>
""", unsafe_allow_html=True)

# 2027 Admission Countdown / Notification Banner
st.markdown(
    '<div class="deadline-card">'
    '<b>📅 2027 Admissions Tracker:</b> WASSCE results window open. University portals expected to open for 2027/2028 admissions soon. Keep your grades and prerequisites ready!'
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

# --- TOP CAMPUS GALLERY (2x2 Grid) ---
st.markdown("### 🏛️ Explore Campus Photos & Vibes")
st.caption("Scroll through snapshots of Ghana's premier institutions:")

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

# --- SECTION 1: ENTER AGGREGATE, PREREQUISITES & FILTER ---
st.markdown("### 1️⃣ Enter Aggregate, Core Grades & Filter")

with st.container():
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    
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
    qualified_df = pd.DataFrame(columns=df.columns)
else:
    qualified_df = filtered_df[user_aggregate <= filtered_df["Cutoff"]].sort_values(by=["Cutoff", "University"])

# --- SECTION 2: AI ADVISOR & METRICS ---
st.markdown("### 2️⃣ AI Advisor Analysis & Summary")

if has_failed_core:
    st.error("⚠️ **Prerequisite Alert:** You selected a grade of D7, E8, or F9 in one of your core subjects. Ghanaian universities require at least a **C6** in English, Core Mathematics, and Integrated Science/Social Studies for degree admissions.")

unique_unis = qualified_df['University'].nunique() if not qualified_df.empty else 0
top_fields = ", ".join(qualified_df['Category'].value_counts().head(3).index.tolist()) if not qualified_df.empty else "N/A"

with st.container():
    st.markdown('<div class="ai-advisor-card">', unsafe_allow_html=True)
    st.markdown(f"<h4 style='margin-top:0; color:#1b5e20;'>💬 Advisor Insights for Aggregate {user_aggregate}</h4>", unsafe_allow_html=True)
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

# Metrics Row
st.markdown(
    f'<div class="metric-container">'
    f'<div class="metric-box"><p>🎯 Your Aggregate</p><h3>{user_aggregate}</h3></div>'
    f'<div class="metric-box"><p>✅ Qualified Courses</p><h3>{len(qualified_df)}</h3></div>'
    f'<div class="metric-box"><p>⭐ Saved Wishlist</p><h3>{len(st.session_state.wishlist)}</h3></div>'
    f'</div>',
    unsafe_allow_html=True
)

# --- SECTION 3: QUALIFIED UNIVERSITY CARDS (TRUE 2x2 MOBILE GRID) ---
st.markdown(f"### 3️⃣ Qualified University Cards ({len(qualified_df)})")
st.caption("Your matched courses arranged side-by-side in a 2x2 card grid:")

with st.container():
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    if not qualified_df.empty:
        top_n = 12
        display_df = qualified_df.head(top_n).reset_index(drop=True)
        
        cards_html = '<div class="course-grid">'
        course_options = []
        
        for i, row in display_df.iterrows():
            diff = row['Cutoff'] - user_aggregate
            badge = "🟢 Safe" if diff >= 3 else ("🟡 Competitive" if diff >= 0 else "🔴 Reach")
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
                f'<div class="course-status">{badge}</div>'
                '</div>'
                '</div>'
            )
        cards_html += '</div>'
        st.markdown(cards_html, unsafe_allow_html=True)
        
        selected_to_save = st.multiselect(
            "⭐ Select courses from the cards above to save to your Wishlist:",
            options=course_options,
            default=[c for c in st.session_state.wishlist if c in course_options]
        )
        
        for item in selected_to_save:
            if item not in st.session_state.wishlist:
                st.session_state.wishlist.append(item)
                st.rerun()

        if len(qualified_df) > top_n:
            with st.expander(f"📂 View remaining {len(qualified_df) - top_n} qualified courses..."):
                for idx, row in qualified_df.iloc[top_n:].iterrows():
                    diff = row['Cutoff'] - user_aggregate
                    cb = "🟢 Safe" if diff >= 3 else ("🟡 Competitive" if diff >= 0 else "🔴 Reach")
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
            label="📥 Download All Qualified Courses (CSV)",
            data=csv_export,
            file_name=f"Pendyn_Qualified_Courses_Agg_{user_aggregate}.csv",
            mime="text/csv"
        )
    else:
        st.warning("No courses match your criteria or core subject prerequisites.")
    st.markdown('</div>', unsafe_allow_html=True)

# --- SECTION 4: SAVED WISHLIST & TOP 3 CHOICE SHARE ---
st.markdown("### 4️⃣ Your Saved Wishlist & Top 3 Choices")
st.caption("Review your bookmarked courses and share your selections instantly via WhatsApp:")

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
        whatsapp_wish_url = f"https://api.whatsapp.com/send?text=Hi!%20Here%20is%20my%20Saved%20University%20Wishlist%20for%20WASSCE%20Aggregate%20{user_aggregate}:%0A{wishlist_text}"
        
        st.markdown(
            f'<a href="{whatsapp_wish_url}" target="_blank">'
            '<button style="background-color:#25D366; color:white; padding:10px 20px; border:none; border-radius:8px; font-weight:bold; cursor:pointer; font-size:0.95rem; margin-top:8px; margin-bottom:15px;">'
            '💬 Share Wishlist via WhatsApp</button></a>',
            unsafe_allow_html=True
        )
    else:
        st.info("Your wishlist is empty. Use the selector below the cards above to bookmark courses.")

    st.markdown("---")
    st.markdown("#### 🏆 Auto-Ranked Top 3 Choices")
    if not qualified_df.empty:
        top_choices = qualified_df.head(3)
        for i, row in top_choices.reset_index(drop=True).iterrows():
            st.markdown(f"**Choice {i+1}:** {row['University']} — {row['Course']} (Cut-off: {row['Cutoff']})")
        
        courses_text = "%0A".join([f"{i+1}. {row['University']} - {row['Course']}" for i, row in top_choices.reset_index(drop=True).iterrows()])
        whatsapp_url = f"https://api.whatsapp.com/send?text=Hi!%20Here%20are%20my%20Top%203%20University%20Choices%20for%20WASSCE%20Aggregate%20{user_aggregate}:%0A{courses_text}"
        
        st.markdown(
            f'<a href="{whatsapp_url}" target="_blank">'
            '<button style="background-color:#25D366; color:white; padding:10px 20px; border:none; border-radius:8px; font-weight:bold; cursor:pointer; font-size:0.95rem; margin-top:8px;">'
            '💬 Share Top 3 via WhatsApp</button></a>',
            unsafe_allow_html=True
        )
    else:
        st.info("Unlock qualified courses above to generate your Top 3 choices.")
    st.markdown('</div>', unsafe_allow_html=True)

# --- SECTION 5: CAMPUS HOSTEL & ACCOMMODATION GUIDE ---
st.markdown("### 5️⃣ Campus Hostel & Accommodation Guide")
st.caption("Explore popular halls and trusted off-campus student hostels across Ghana's major institutions:")

with st.container():
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    hostel_uni = st.selectbox("Select Institution for Hostel Info:", [
        "University of Ghana (Legon)",
        "KNUST (Kumasi)",
        "University of Cape Coast (UCC)",
        "Ashesi University"
    ], key="hostel_select")
    
    hostels_data = {
        "University of Ghana (Legon)": [
            {"name": "Traditional Halls (Legon, Akuafo, Sarbah, Commonwealth, Volta)", "type": "On-Campus Traditional", "price": "GHS 1,500 – 3,000 / year"},
            {"name": "UGEL Hostels (Pentagon, Evandy, Bani, TF)", "type": "On-Campus Private", "price": "GHS 4,500 – 8,500 / year"}
        ],
        "KNUST (Kumasi)": [
            {"name": "Traditional Halls (Katanga, Conti, Republic, Independence, Queens, Africa)", "type": "On-Campus Traditional", "price": "GHS 1,600 – 3,200 / year"},
            {"name": "Ayeduase & Kotei Private Hostels (Frontline, Canam, Evandy)", "type": "Off-Campus Popular", "price": "GHS 4,000 – 8,000 / year"}
        ],
        "University of Cape Coast (UCC)": [
            {"name": "Traditional Halls (Casford, Atlantic, Oguaa, Adehye, Valco)", "type": "On-Campus Traditional", "price": "GHS 1,400 – 2,800 / year"},
            {"name": "Amamoma & Science Private Hostels", "type": "Off-Campus Popular", "price": "GHS 3,500 – 6,500 / year"}
        ],
        "Ashesi University": [
            {"name": "On-Campus Residential Housing (Dufie, Sisulu, Wangari Maathai)", "type": "On-Campus Residential", "price": "Included / Billed per semester"},
            {"name": "Berekuso Off-Campus Hostels (Tanko, Hosanna)", "type": "Off-Campus Walking Distance", "price": "GHS 4,500 – 7,500 / year"}
        ]
    }
    
    for h in hostels_data[hostel_uni]:
        st.markdown(
            f'<div class="info-box">'
            f'<h4 style="margin:0; color:#1b5e20;">🏠 {h["name"]}</h4>'
            f'<p style="margin:4px 0; font-size:0.85rem;"><b>Category:</b> {h["type"]}</p>'
            f'<p style="margin:0; font-size:0.85rem; color:#2e7d32;"><b>Est. Annual Cost:</b> {h["price"]}</p>'
            f'</div>',
            unsafe_allow_html=True
        )
    st.markdown('</div>', unsafe_allow_html=True)

# --- SECTION 6: SCHOLARSHIPS & FINANCIAL AID FINDER ---
st.markdown("### 6️⃣ 2027 Scholarships & Financial Aid Finder")
st.caption("Key funding opportunities available to incoming Ghanaian tertiary students:")

with st.container():
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    scholarships = [
        {
            "title": "🇬🇭 GETFund Local Undergraduate Scholarship",
            "coverage": "Tuition & Academic Facility User Fees",
            "eligibility": "Ghanaian citizens admitted into accredited local tertiary institutions with strong academic records or financial need.",
            "portal": "scholarships.getfund.gov.gh"
        },
        {
            "title": "🌍 Mastercard Foundation Scholars Program (KNUST, UG & Ashesi)",
            "coverage": "Full Tuition, Accommodation, Books & Monthly Stipend",
            "eligibility": "Academically talented young Africans facing economic barriers with demonstrated leadership potential.",
            "portal": "Partner university financial aid portals"
        },
        {
            "title": "🛢️ GNPC Foundation Local Scholarship",
            "coverage": "Tuition, Living Allowance & Dissertation Support",
            "eligibility": "Ghanaian students pursuing STEM, Agriculture, or Vocational/Technical degrees at public universities.",
            "portal": "gnpcfoundation.org"
        },
        {
            "title": "🎓 MTN Ghana Foundation Bright Scholarship",
            "coverage": "Tuition, Accommodation & Stipend for Books",
            "eligibility": "Brilliant but needy Ghanaian students admitted to public tertiary institutions (priority for ICT & Engineering).",
            "portal": "mtn.com.gh/foundation"
        }
    ]
    
    for s in scholarships:
        st.markdown(
            f'<div class="info-box">'
            f'<h4 style="margin:0; color:#1b5e20;">{s["title"]}</h4>'
            f'<p style="margin:4px 0; font-size:0.85rem;"><b>Coverage:</b> {s["coverage"]}</p>'
            f'<p style="margin:4px 0; font-size:0.85rem;"><b>Who Qualifies:</b> {s["eligibility"]}</p>'
            f'<p style="margin:0; font-size:0.8rem; color:#555;"><b>Official Portal:</b> {s["portal"]}</p>'
            f'</div>',
            unsafe_allow_html=True
        )
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("---")
st.markdown("<p style='text-align: center; color: gray; font-size: 0.8rem;'>Built by Pendyn • Always verify final cut-offs against official 2027 university admission brochures.</p>", unsafe_allow_html=True)
