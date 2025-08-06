import pdfplumber

def extract_text(file):
    if file.name.endswith('.pdf'):
        with pdfplumber.open(file) as pdf:
            return "\n".join(page.extract_text() for page in pdf.pages if page.extract_text())
    else:
        return file.read().decode('utf-8')

def classify_and_summarize(file):
    text = extract_text(file)
    # Simulated logic (replace with ML model)
    category = "General Report" if "report" in text.lower() else "Uncategorized"
    summary = text[:400] + "..." if len(text) > 400 else text
    return summary.strip(), category
