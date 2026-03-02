"""
app.py — AI Resume–Job Description Matching System
====================================================
A premium Streamlit web application that:
  • Accepts a PDF resume upload and a pasted job description
  • Computes a TF-IDF cosine similarity match score
  • Detects missing skills via a predefined skill bank
  • Generates actionable improvement suggestions

Run with:  streamlit run app.py
"""

import streamlit as st
from parser import extract_text_from_bytes
from preprocess import preprocess_text
from matcher import compute_match_score
from skills import detect_skill_gap, get_matched_skills, extract_skills_from_text
from suggestions import generate_feedback, get_match_category


# ─────────────────────────────────────────────
# Page Config
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="ResumeAI — Smart Resume Analyzer",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
# Custom CSS for premium look & feel
# ─────────────────────────────────────────────
st.markdown("""
<style>
    /* ---------- Google Font ---------- */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

    /* ---------- Global ---------- */
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    /* ---------- Main background gradient ---------- */
    .stApp {
        background: linear-gradient(135deg, #0f0c29 0%, #1a1a2e 40%, #16213e 100%);
    }

    /* ---------- Hero header ---------- */
    .hero-container {
        text-align: center;
        padding: 2.5rem 1rem 1.5rem 1rem;
    }
    .hero-title {
        font-size: 2.8rem;
        font-weight: 800;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.3rem;
        letter-spacing: -0.5px;
    }
    .hero-subtitle {
        font-size: 1.1rem;
        color: #a0aec0;
        font-weight: 400;
        margin-top: 0;
    }

    /* ---------- Glass cards ---------- */
    .glass-card {
        background: rgba(255, 255, 255, 0.04);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border-radius: 16px;
        border: 1px solid rgba(255, 255, 255, 0.08);
        padding: 1.8rem;
        margin-bottom: 1.2rem;
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }
    .glass-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 32px rgba(102, 126, 234, 0.15);
    }
    .card-title {
        font-size: 1.15rem;
        font-weight: 700;
        color: #e2e8f0;
        margin-bottom: 0.8rem;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }

    /* ---------- Score ring ---------- */
    .score-container {
        display: flex;
        flex-direction: column;
        align-items: center;
        padding: 1rem 0;
    }
    .score-ring {
        width: 180px;
        height: 180px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 2.8rem;
        font-weight: 800;
        color: #fff;
        margin-bottom: 1rem;
        position: relative;
    }
    .score-ring::before {
        content: '';
        position: absolute;
        inset: -4px;
        border-radius: 50%;
        padding: 4px;
        background: conic-gradient(var(--ring-color) var(--ring-pct), rgba(255,255,255,0.08) 0);
        -webkit-mask: radial-gradient(farthest-side, transparent calc(100% - 6px), #fff calc(100% - 5px));
        mask: radial-gradient(farthest-side, transparent calc(100% - 6px), #fff calc(100% - 5px));
    }
    .score-label {
        font-size: 1.3rem;
        font-weight: 600;
    }

    /* ---------- Skill pills ---------- */
    .skill-pill {
        display: inline-block;
        padding: 0.35rem 0.85rem;
        border-radius: 20px;
        font-size: 0.82rem;
        font-weight: 600;
        margin: 0.25rem;
    }
    .skill-matched {
        background: rgba(0, 200, 83, 0.15);
        color: #69f0ae;
        border: 1px solid rgba(0, 200, 83, 0.3);
    }
    .skill-missing {
        background: rgba(255, 23, 68, 0.15);
        color: #ff8a80;
        border: 1px solid rgba(255, 23, 68, 0.3);
    }

    /* ---------- Suggestion items ---------- */
    .suggestion-item {
        background: rgba(255, 255, 255, 0.03);
        border-left: 3px solid #667eea;
        border-radius: 0 8px 8px 0;
        padding: 0.75rem 1rem;
        margin-bottom: 0.6rem;
        color: #cbd5e0;
        font-size: 0.92rem;
        line-height: 1.5;
    }

    /* ---------- Stat boxes ---------- */
    .stat-box {
        text-align: center;
        padding: 1.2rem 0.5rem;
    }
    .stat-value {
        font-size: 2rem;
        font-weight: 800;
        background: linear-gradient(135deg, #667eea, #764ba2);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .stat-label {
        font-size: 0.82rem;
        color: #718096;
        margin-top: 0.3rem;
        font-weight: 500;
    }

    /* ---------- Sidebar ---------- */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1a1a2e 0%, #16213e 100%);
        border-right: 1px solid rgba(255, 255, 255, 0.06);
    }
    section[data-testid="stSidebar"] .stMarkdown h1,
    section[data-testid="stSidebar"] .stMarkdown h2,
    section[data-testid="stSidebar"] .stMarkdown h3 {
        color: #e2e8f0;
    }
    section[data-testid="stSidebar"] .stMarkdown p,
    section[data-testid="stSidebar"] .stMarkdown li {
        color: #a0aec0;
        font-size: 0.9rem;
    }

    /* ---------- File uploader & text area ---------- */
    .stFileUploader, .stTextArea textarea {
        border-radius: 12px !important;
    }
    .stTextArea textarea {
        min-height: 180px !important;
        background: rgba(255,255,255,0.04) !important;
        border: 1px solid rgba(255,255,255,0.1) !important;
        color: #e2e8f0 !important;
    }

    /* ---------- Analyze button ---------- */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
        color: #ffffff !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 0.7rem 2.5rem !important;
        font-size: 1.05rem !important;
        font-weight: 600 !important;
        letter-spacing: 0.3px;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.35) !important;
    }
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.5) !important;
    }

    /* ---------- Divider ---------- */
    hr {
        border-color: rgba(255, 255, 255, 0.06) !important;
    }

    /* ---------- Footer ---------- */
    .footer {
        text-align: center;
        color: #4a5568;
        font-size: 0.82rem;
        padding: 2rem 0 1rem 0;
    }
    .footer a {
        color: #667eea;
        text-decoration: none;
    }
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# Sidebar
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🎯 ResumeAI")
    st.markdown("---")
    st.markdown("### How it works")
    st.markdown("""
    1. **Upload** your resume in PDF format
    2. **Paste** the target job description
    3. **Analyze** to get your match report
    """)
    st.markdown("---")
    st.markdown("### Match Categories")
    st.markdown("""
    - 🟢 **≥ 75%** — Strong Match
    - 🟡 **50–74%** — Moderate Match
    - 🔴 **< 50%** — Needs Improvement
    """)
    st.markdown("---")
    st.markdown("### Tech Stack")
    st.markdown("""
    - 🐍 Python & NLTK
    - 📊 TF-IDF + Cosine Similarity
    - 📄 PDFMiner for extraction
    - 🖥️ Streamlit UI
    """)


# ─────────────────────────────────────────────
# Hero Header
# ─────────────────────────────────────────────
st.markdown("""
<div class="hero-container">
    <div class="hero-title">ResumeAI Analyzer</div>
    <p class="hero-subtitle">
        AI-powered resume screening &amp; candidate feedback — powered by NLP
    </p>
</div>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# Input Section
# ─────────────────────────────────────────────
col_resume, col_jd = st.columns(2, gap="large")

with col_resume:
    st.markdown("""
    <div class="card-title">📄 Upload Resume</div>
    """, unsafe_allow_html=True)
    resume_file = st.file_uploader(
        "Upload your resume (PDF)",
        type=["pdf"],
        label_visibility="collapsed",
        help="Supported format: PDF",
    )
    if resume_file:
        st.success(f"✅ Uploaded: **{resume_file.name}**")

with col_jd:
    st.markdown("""
    <div class="card-title">💼 Job Description</div>
    """, unsafe_allow_html=True)
    jd_text = st.text_area(
        "Paste the job description here",
        height=220,
        label_visibility="collapsed",
        placeholder="Paste the full job description here…",
    )

st.markdown("")

# Center the Analyze button
_, btn_col, _ = st.columns([2, 1, 2])
with btn_col:
    analyze_clicked = st.button("🔍  Analyze Match", use_container_width=True)


# ─────────────────────────────────────────────
# Analysis Logic
# ─────────────────────────────────────────────
if analyze_clicked:
    # --- Validate inputs ---
    if not resume_file and not jd_text:
        st.error("⚠️ Please upload a resume **and** paste a job description.")
        st.stop()
    if not resume_file:
        st.error("⚠️ Please upload a resume in PDF format.")
        st.stop()
    if not jd_text or not jd_text.strip():
        st.error("⚠️ Please paste a job description.")
        st.stop()

    # --- Extract & preprocess ---
    with st.spinner("🔄 Extracting text from resume…"):
        raw_resume = extract_text_from_bytes(resume_file.getvalue())
        if not raw_resume.strip():
            st.error(
                "❌ Could not extract text from the uploaded PDF. "
                "Please ensure it is not a scanned image."
            )
            st.stop()

    with st.spinner("⚙️ Preprocessing & computing match…"):
        # Preprocess both texts
        resume_clean = preprocess_text(raw_resume)
        jd_clean = preprocess_text(jd_text)

        # Compute match score
        score, raw_sim = compute_match_score(resume_clean, jd_clean)

        # Detect skills (use raw texts for better phrase matching)
        missing_skills = detect_skill_gap(raw_resume, jd_text)
        matched_skills = get_matched_skills(raw_resume, jd_text)
        jd_skills = extract_skills_from_text(jd_text)
        resume_skills = extract_skills_from_text(raw_resume)

        # Generate feedback
        category_label, category_emoji, category_color = get_match_category(score)
        suggestions = generate_feedback(score, missing_skills)

    # ────────────── Results ──────────────
    st.markdown("---")
    # Invisible anchor for auto-scroll
    st.markdown('<div id="results-anchor"></div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="hero-container" style="padding: 1rem 0 0.5rem 0;">
        <div class="hero-title" style="font-size: 1.8rem;">📊 Analysis Results</div>
    </div>
    """, unsafe_allow_html=True)

    # --- Row 1: Score ring + Stats ---
    r1_col1, r1_col2 = st.columns([1, 2], gap="large")

    with r1_col1:
        ring_pct = f"{min(score, 100):.0f}%"
        st.markdown(f"""
        <div class="glass-card">
            <div class="score-container">
                <div class="score-ring"
                     style="--ring-color: {category_color}; --ring-pct: {ring_pct};
                            background: rgba(255,255,255,0.03);">
                    {score:.1f}%
                </div>
                <div class="score-label" style="color: {category_color};">
                    {category_label}
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with r1_col2:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)

        s1, s2, s3, s4 = st.columns(4)
        with s1:
            st.markdown(f"""
            <div class="stat-box">
                <div class="stat-value">{len(jd_skills)}</div>
                <div class="stat-label">JD Skills Found</div>
            </div>
            """, unsafe_allow_html=True)
        with s2:
            st.markdown(f"""
            <div class="stat-box">
                <div class="stat-value">{len(matched_skills)}</div>
                <div class="stat-label">Skills Matched</div>
            </div>
            """, unsafe_allow_html=True)
        with s3:
            st.markdown(f"""
            <div class="stat-box">
                <div class="stat-value">{len(missing_skills)}</div>
                <div class="stat-label">Skills Missing</div>
            </div>
            """, unsafe_allow_html=True)
        with s4:
            word_count = len(raw_resume.split())
            st.markdown(f"""
            <div class="stat-box">
                <div class="stat-value">{word_count}</div>
                <div class="stat-label">Resume Words</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown('</div>', unsafe_allow_html=True)

    # --- Row 2: Skills breakdown ---
    sk_col1, sk_col2 = st.columns(2, gap="large")

    with sk_col1:
        pills = ""
        if matched_skills:
            for skill in matched_skills:
                pills += f'<span class="skill-pill skill-matched">{skill.title()}</span>'
        else:
            pills = '<span style="color:#718096;font-size:0.9rem;">No matching skills detected</span>'

        st.markdown(f"""
        <div class="glass-card">
            <div class="card-title">✅ Matched Skills</div>
            <div>{pills}</div>
        </div>
        """, unsafe_allow_html=True)

    with sk_col2:
        pills = ""
        if missing_skills:
            for skill in missing_skills:
                pills += f'<span class="skill-pill skill-missing">{skill.title()}</span>'
        else:
            pills = '<span style="color:#69f0ae;font-size:0.9rem;">No missing skills — great job! 🎉</span>'

        st.markdown(f"""
        <div class="glass-card">
            <div class="card-title">❌ Missing Skills</div>
            <div>{pills}</div>
        </div>
        """, unsafe_allow_html=True)

    # --- Row 3: Suggestions ---
    suggestion_html = ""
    for s in suggestions:
        suggestion_html += f'<div class="suggestion-item">{s}</div>'

    st.markdown(f"""
    <div class="glass-card">
        <div class="card-title">💡 Improvement Suggestions</div>
        {suggestion_html}
    </div>
    """, unsafe_allow_html=True)

    # --- Row 4: Extracted text preview (collapsible) ---
    with st.expander("📝 View Extracted Resume Text"):
        st.text(raw_resume[:3000] + ("…" if len(raw_resume) > 3000 else ""))

    # --- Auto-scroll to results after analysis ---
    st.components.v1.html(
        """
        <script>
            // Wait for the DOM to settle, then scroll to results
            setTimeout(function() {
                const anchor = window.parent.document.getElementById('results-anchor');
                if (anchor) {
                    anchor.scrollIntoView({ behavior: 'smooth', block: 'start' });
                }
            }, 300);
        </script>
        """,
        height=0,
    )


# ─────────────────────────────────────────────
# Footer
# ─────────────────────────────────────────────
st.markdown("---")
st.markdown("""
<div class="footer">
    Built with ❤️ using Python, NLP &amp; Streamlit &nbsp;|&nbsp;
    <a href="#">ResumeAI</a> — AI-Powered Resume Analysis
</div>
""", unsafe_allow_html=True)
