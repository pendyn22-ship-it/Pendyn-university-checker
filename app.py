import streamlit as st
import pandas as pd

# Page Configuration
st.set_page_config(page_title="Pendyn's University Checker 2027", page_icon="🎓", layout="centered")

# Initialize Session State for Saved Wishlist
if "wishlist" not in st.session_state:
    st.session_state.wishlist = []

# Custom CSS for Modern Card UI & 2x2 Grid Layout
st.markdown("""
    <style>
    .main {
        background-color: #f8f9fa;
    }
    .hero-banner {
        background: linear-gradient(rgba(27, 94, 32, 0.8), rgba(46, 125, 50, 0.85)), 
                    url('https://images.unsplash.com/photo-1523050854058-8df90110c9f1?q=80&w=1000&auto=format&fit=crop');
        background-size: cover;
        background-position: center;
        color: white;
        padding: 2rem 1.5rem;
        border-radius: 14px;
        margin-bottom: 1.2rem;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.12);
        text-align: center;
    }
    .hero-banner h1 {
        color: white !important;
        margin-bottom: 0.4rem;
        font-size: 1.8rem;
    }
    .hero-banner p {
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
    /* 2x2 Grid Card Styling matching your sketch */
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
    .course-sketch-card {
        background: #ffffff;
        border: 1.5px solid #c8e6c9;
        border-top: 5px solid #2e7d32;
        padding: 14px;
        border-radius: 10px;
        box-shadow: 0 2px 6px rgba(0,0,0,0.04);
        margin-bottom: 10px;
        min-height: 130px;
    }
    </style>
""", unsafe_allow_html=True)

# Top Hero Welcome Banner with Graduate Background Image
st.markdown("""
    <div class="hero-banner">
        <h1>👋 WELCOME TO PENDYN'S 2027 CHECKER</h1>
        <p>Your ultimate companion for calculating WASSCE aggregates, exploring top university campuses, and securing your admission.</p>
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

# --- TOP CAMPUS GALLERY (Scrollable / Grid view of nice unis) ---
st.markdown("### 🏛️ Explore Campus Photos & Vibes")
st.caption("Scroll through snapshots of Ghana's premier institutions:")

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
        <div class="metric-box">
            <p>⭐ Saved Wishlist</p>
            <h3>{len(st.session_state.wishlist)}</h3>
        </div>
    </div>
""", unsafe_allow_html=True)


# --- SECTION 3: QUALIFIED UNIVERSITY CARDS ARRANGED IN 2x2 SKETCH GRID ---
st.markdown(f"### 3️⃣ Qualified University Cards ({len(qualified_df)})")
st.caption("Your matched courses arranged neatly in a 2x2 card grid layout:")

with st.container():
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    if not qualified_df.empty:
        top_n = 12
        display_df = qualified_df.head(top_n).reset_index(drop=True)
        
        # True 2x2 Grid pairing rows
        for i in range(0, len(display_df), 2):
            col1, col2 = st.columns(2)
            
            with col1:
                row1 = display_df.iloc[i]
                diff1 = row1['Cutoff'] - user_aggregate
                badge1 = "🟢 Safe" if diff1 >= 3 else ("🟡 Competitive" if diff1 >= 0 else "🔴 Reach")
                c_id1 = f"{row1['University']} — {row1['Course']} (Cut-off: {row1['Cutoff']})"
                
                st.markdown(f"""
                    <div class="course-sketch-card">
                        <b style="color:#1b5e20; font-size:0.85rem;">🏛️ {row1['University']}</b><br>
                        <span style="font-size:0.8rem; font-weight:600; color:#333;">{row1['Course']}</span><br>
                        <span style="font-size:0.75rem; color:#666;">Field: {row1['Category']}</span><br>
                        <span style="font-size:0.75rem; font-weight:bold; color:#2e7d32;">Status: {badge1}</span>
                    </div>
                """, unsafe_allow_html=True)
                
                if c_id1 in st.session_state.wishlist:
                    st.text("⭐ Saved in Wishlist")
                else:
                    if st.button("➕ Save Card", key=f"save_sketch_{i}"):
                        st.session_state.wishlist.append(c_id1)
                        st.rerun()

            if i + 1 < len(display_df):
                with col2:
                    row2 = display_df.iloc[i+1]
                    diff2 = row2['Cutoff'] - user_aggregate
                    badge2 = "🟢 Safe" if diff2 >= 3 else ("🟡 Competitive" if diff2 >= 0 else "🔴 Reach")
                    c_id2 = f"{row2['University']} — {row2['Course']} (Cut-off: {row2['Cutoff']})"
                    
                    st.markdown(f"""
                        <div class="course-sketch-card">
                            <b style="color:#1b5e20; font-size:0.85rem;">🏛️ {row2['University']}</b><br>
                            <span style="font-size:0.8rem; font-weight:600; color:#333;">{row2['Course']}</span><br>
                            <span style="font-size:0.75rem; color:#666;">Field: {row2['Category']}</span><br>
                            <span style="font-size:0.75rem; font-weight:bold; color:#2e7d32;">Status: {badge2}</span>
                        </div>
                    """, unsafe_allow_html=True)
                    
                    if c_id2 in st.session_state.wishlist:
                        st.text("⭐ Saved in Wishlist")
                    else:
                        if st.button("➕ Save Card", key=f"save_sketch_{i+1}"):
                            st.session_state.wishlist.append(c_id2)
                            st.rerun()

        # Drawer for remaining courses if any exceed top 12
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
        st.info("Your wishlist is empty. Tap '➕ Save Card' on any university card above.")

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
        st.markdown(f"""
            <div class="info-box">
                <h4 style="margin:0; color:#1b5e20;">🏠 {h['name']}</h4>
                <p style="margin:4px 0; font-size:0.85rem;"><b>Category:</b> {h['type']}</p>
                <p style="margin:0; font-size:0.85rem; color:#2e7d32;"><b>Est. Annual Cost:</b> {h['price']}</p>
            </div>
        """, unsafe_allow_html=True)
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
            "portal": "partner university financial aid portals"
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
        st.markdown(f"""
            <div class="info-box">
                <h4 style="margin:0; color:#1b5e20;">{s['title']}</h4>
                <p style="margin:4px 0; font-size:0.85rem;"><b>Coverage:</b> {s['coverage']}</p>
                <p style="margin:4px 0; font-size:0.85rem;"><b>Who Qualifies:</b> {s['eligibility']}</p>
                <p style="margin:0; font-size:0.8rem; color:#555;"><b>Official Portal:</b> {s['portal']}</p>
            </div>
        """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("---")
st.markdown("<p style='text-align: center; color: gray; font-size: 0.8rem;'>Built by Pendyn • Always verify final cut-offs against official 2027 university admission brochures.</p>", unsafe_allow_html=True)
