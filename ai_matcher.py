from sentence_transformers import SentenceTransformer, util
import google.generativeai as genai
import streamlit as st

_model = None

def get_embedder():
    global _model
    if _model is None:
        _model = SentenceTransformer("all-MiniLM-L6-v2")
    return _model

def rank_jobs(resume_text, jobs):
    """Return jobs sorted by cosine similarity score, highest first."""
    model = get_embedder()
    resume_emb = model.encode(resume_text, convert_to_tensor=True)
    job_texts = [j["description"] for j in jobs]
    job_embs = model.encode(job_texts, convert_to_tensor=True)

    scores = util.cos_sim(resume_emb, job_embs)[0]
    for job, score in zip(jobs, scores):
        job["score"] = float(score)

    return sorted(jobs, key=lambda j: j["score"], reverse=True)

def explain_match(resume_text, job):
    """Use Gemini to explain the match and list skill gaps."""
    try:
        genai.configure(api_key=st.secrets["GEMINI_API_KEY"])
        model = genai.GenerativeModel("gemini-3.6-flash")
        prompt = f"""
        Resume:
        {resume_text[:2000]}

        Job Title: {job['title']}
        Job Description:
        {job['description'][:1500]}

        In under 100 words, explain why this candidate is a good fit for this
        role, then list 2-3 missing skills as bullet points.
        """
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Could not generate explanation right now ({e})."