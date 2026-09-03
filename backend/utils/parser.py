"""Extract raw text from resume files (PDF, DOCX, TXT)."""
import docx
import pdfplumber


def extract_text(filepath: str, ext: str) -> str:
    if ext == "pdf":
        return _extract_pdf(filepath)
    if ext == "docx":
        return _extract_docx(filepath)
    if ext == "txt":
        with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
            return f.read()
    raise ValueError(f"Unsupported file type: {ext}")


def _extract_pdf(filepath: str) -> str:
    text = []
    with pdfplumber.open(filepath) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text.append(page_text)
    return "\n".join(text)


def _extract_docx(filepath: str) -> str:
    doc = docx.Document(filepath)
    return "\n".join(p.text for p in doc.paragraphs)
