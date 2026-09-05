# 🎯 JobMatch AI

An AI-powered resume-to-job matcher that ranks job postings by relevance to your resume and uses Google Gemini to explain *why* each match works and what skills are missing.

**Live Demo:** (https://jobmatch-ai-quw9pxp84znzraer6ovcmn.streamlit.app/)

## 🧠 Approach

The app takes a resume upload (PDF or TXT), extracts and cleans the text, then embeds it using `sentence-transformers` (all-MiniLM-L6-v2). Job postings are fetched from the Adzuna API (with a static fallback list if the API is unavailable), embedded the same way, and ranked by cosine similarity against the resume.

For each top match, the Gemini API generates a natural-language explanation of why the candidate fits the role, along with a list of missing skills — this is the core Generative AI component, going beyond plain similarity scoring to produce actual reasoning about the match.

## ⚙️ Tech Stack

| Component | Technology |
|---|---|
| Frontend & deployment | Streamlit |
| Resume parsing | pdfplumber |
| Job data | Adzuna API (with static fallback) |
| Embeddings / matching | sentence-transformers (all-MiniLM-L6-v2) |
| Match explanation | Google Gemini API |

## 🚀 Features

- Upload a resume (PDF or TXT) and get instantly ranked job matches
- Color-coded match-score badges (high / medium / low relevance)
- AI-generated explanation of fit + skill gaps for each job
- Graceful fallback to a static job list if the live job API fails

## 🛠️ Running Locally

```bash
git clone https://github.com/charanya22/JobMatch-AI.git
cd JobMatch-AI
python -m venv venv
venv\Scripts\activate       # Windows
pip install -r requirements.txt
```

Create `.streamlit/secrets.toml` with:
```toml
  GEMINI_API_KEY ="your-gemini-key"
Then run:
```bash
streamlit run app.py
```

## 📂 Project Structure
JobMatch-AI/
├── app.py # Streamlit UI
├── resume_parser.py # Resume text extraction
├── job_data.py # Job fetching (Adzuna + fallback)
├── ai_matcher.py # Embedding-based ranking + Gemini explanations
├── requirements.txt
└── README.md
## 👤 Author

Kotipalli Satya Charanya — built as part of a Generative AI Developer Intern Build Sprint.
