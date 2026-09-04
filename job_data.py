import requests
import streamlit as st

FALLBACK_JOBS = [
    {"title": "Data Analyst", "company": "Acme Corp",
     "description": "Looking for a data analyst skilled in SQL, Python, and Power BI dashboards."},
    {"title": "Machine Learning Intern", "company": "TechNova",
     "description": "Seeking ML intern with experience in classification models, NLP, and scikit-learn."},
    {"title": "GenAI Developer", "company": "InnovateX",
     "description": "Build LLM-powered applications using prompt engineering, embeddings, and Python."},
    # add 12-17 more so you have a realistic list
]

def fetch_jobs(query="data analyst", location="India"):
    """Try Adzuna API; fall back to static list if it fails."""
    try:
        app_id = st.secrets["ADZUNA_APP_ID"]
        app_key = st.secrets["ADZUNA_APP_KEY"]
        url = f"https://api.adzuna.com/v1/api/jobs/in/search/1"
        params = {
            "app_id": app_id,
            "app_key": app_key,
            "what": query,
            "results_per_page": 20,
        }
        resp = requests.get(url, params=params, timeout=8)
        resp.raise_for_status()
        results = resp.json().get("results", [])
        jobs = [
            {
                "title": r.get("title", "Untitled"),
                "company": r.get("company", {}).get("display_name", "Unknown"),
                "description": r.get("description", ""),
            }
            for r in results
        ]
        return jobs if jobs else FALLBACK_JOBS
    except Exception:
        return FALLBACK_JOBS