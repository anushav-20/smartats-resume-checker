"""Core ATS scoring logic: keyword match + semantic similarity + structure check."""
import re
import spacy
from collections import Counter

nlp = spacy.load("en_core_web_md")

EXPECTED_SECTIONS = ["experience", "education", "skills", "projects", "summary"]
STOPWORDS = nlp.Defaults.stop_words


def _clean_tokens(text: str):
    doc = nlp(text.lower())
    return [
        token.lemma_ for token in doc
        if token.is_alpha and token.lemma_ not in STOPWORDS and len(token.lemma_) > 2
    ]


def _extract_keywords(text: str, top_n: int = 30):
    tokens = _clean_tokens(text)
    counts = Counter(tokens)
    return [word for word, _ in counts.most_common(top_n)]


def _semantic_similarity(resume_text: str, jd_text: str) -> float:
    resume_doc = nlp(resume_text[:100000])
    jd_doc = nlp(jd_text[:100000])
    if not resume_doc.vector_norm or not jd_doc.vector_norm:
        return 0.0
    return round(resume_doc.similarity(jd_doc) * 100, 1)


def _keyword_match(resume_text: str, jd_text: str):
    jd_keywords = set(_extract_keywords(jd_text, top_n=40))
    resume_tokens = set(_clean_tokens(resume_text))

    matched = sorted(jd_keywords & resume_tokens)
    missing = sorted(jd_keywords - resume_tokens)

    match_pct = round(len(matched) / len(jd_keywords) * 100, 1) if jd_keywords else 0.0
    return match_pct, matched, missing


def _structure_check(resume_text: str):
    text_lower = resume_text.lower()
    found = [s for s in EXPECTED_SECTIONS if s in text_lower]
    missing = [s for s in EXPECTED_SECTIONS if s not in text_lower]

    has_email = bool(re.search(r"[\w.+-]+@[\w-]+\.[a-zA-Z]{2,}", resume_text))
    has_phone = bool(re.search(r"(\+?\d[\d\s-]{8,}\d)", resume_text))

    return {
        "sections_found": found,
        "sections_missing": missing,
        "has_email": has_email,
        "has_phone": has_phone,
    }


def compute_ats_score(resume_text: str, jd_text: str) -> dict:
    semantic_score = _semantic_similarity(resume_text, jd_text)
    keyword_score, matched_keywords, missing_keywords = _keyword_match(resume_text, jd_text)
    structure = _structure_check(resume_text)

    structure_score = (
        (len(structure["sections_found"]) / len(EXPECTED_SECTIONS)) * 100 * 0.7
        + (structure["has_email"] + structure["has_phone"]) / 2 * 100 * 0.3
    )

    overall = round(
        keyword_score * 0.5 + semantic_score * 0.3 + structure_score * 0.2, 1
    )

    if overall >= 80:
        verdict = "Excellent match — strong alignment with the job description."
    elif overall >= 60:
        verdict = "Good match — a few improvements could strengthen your resume."
    elif overall >= 40:
        verdict = "Moderate match — consider adding more relevant keywords."
    else:
        verdict = "Low match — significant gaps versus the job description."

    return {
        "overall_score": min(overall, 100),
        "semantic_similarity": semantic_score,
        "keyword_match_pct": keyword_score,
        "matched_keywords": matched_keywords,
        "missing_keywords": missing_keywords[:20],
        "structure": structure,
        "verdict": verdict,
    }
