import streamlit as st
from resume_parser import extract_resume_text
from job_data import fetch_jobs
from ai_matcher import rank_jobs, explain_match

st.set_page_config(page_title="JobMatch AI", page_icon="🎯", layout="wide")

# ---- Custom CSS ----
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #F5F3FF 0%, #FDF2F8 100%);
}
.main-title {
    font-size: 2.6rem;
    font-weight: 800;
    background: linear-gradient(90deg, #6366F1, #EC4899);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 0;
}
.subtitle {
    color: #6B7280;
    font-size: 1.05rem;
    margin-top: 0;
    margin-bottom: 1.5rem;
}
.job-card {
    border-radius: 14px;
    padding: 1.2rem 1.5rem;
    margin-bottom: 1rem;
    border: 1px solid #E5E7EB;
    background: #FAFAFA;
}
.badge {
    display: inline-block;
    padding: 4px 14px;
    border-radius: 999px;
    font-weight: 700;
    font-size: 0.85rem;
    color: white;
}
.badge-high { background: #10B981; }
.badge-mid  { background: #F59E0B; }
.badge-low  { background: #9CA3AF; }
.explain-box {
    background: #EEF2FF;
    border-left: 4px solid #6366F1;
    border-radius: 8px;
    padding: 1rem 1.2rem;
    margin-top: 0.8rem;
}
.missing-box {
    background: #FEF2F2;
    border-left: 4px solid #EF4444;
    border-radius: 8px;
    padding: 0.8rem 1.2rem;
    margin-top: 0.6rem;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<p class="main-title">🎯 JobMatch AI</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Upload your resume and get AI-ranked job matches with explanations</p>', unsafe_allow_html=True)

uploaded_file = st.file_uploader("📄 Upload your resume (PDF or TXT)", type=["pdf", "txt"])

def score_badge(score):
    if score >= 0.55:
        return f'<span class="badge badge-high">🔥 {score:.0%} Match</span>'
    elif score >= 0.40:
        return f'<span class="badge badge-mid">⚡ {score:.0%} Match</span>'
    else:
        return f'<span class="badge badge-low">{score:.0%} Match</span>'

if uploaded_file:
    with st.spinner("Reading your resume..."):
        resume_text = extract_resume_text(uploaded_file)

    if not resume_text:
        st.error("Couldn't extract text from this file. Try a different one.")
    else:
        with st.spinner("Fetching jobs..."):
            jobs = fetch_jobs()

        with st.spinner("Ranking matches..."):
            ranked = rank_jobs(resume_text, jobs)

        st.markdown("### 🏆 Top Matches")

        for job in ranked[:10]:
            st.markdown(f"""
            <div class="job-card">
                <h4 style="margin-bottom:4px;">💼 {job['title']} @ {job['company']}</h4>
                {score_badge(job['score'])}
            </div>
            """, unsafe_allow_html=True)

            with st.expander("View details"):
                st.write(job["description"][:400])
                if st.button(f"✨ Explain match: {job['title']}", key=job['title']):
                    with st.spinner("Generating explanation..."):
                        result = explain_match(resume_text, job)
                        st.markdown(f'<div class="explain-box">{result}</div>', unsafe_allow_html=True)
else:
    st.info("👆 Upload a resume to see your top job matches.")