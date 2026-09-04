import pdfplumber

def extract_resume_text(uploaded_file):
    """Extract raw text from an uploaded PDF or txt resume."""
    if uploaded_file.name.endswith(".pdf"):
        text = ""
        with pdfplumber.open(uploaded_file) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
        return text.strip()
    else:
        # .txt fallback
        return uploaded_file.read().decode("utf-8").strip()