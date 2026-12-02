# Architecture

This document explains how SmartATS is put together. The [README](../README.md) gives the overview.

## 1. Goals

- Explain the match, not just score it.
- Keep scoring logic independent of the web layer.

## 2. Modules

```
smartats-resume-checker/
├── backend/
│   ├── utils/
│   │   ├── parser.py             # PDF, DOCX and TXT to text
│   │   └── scorer.py             # Keyword, semantic and structure scores
│   ├── app.py                    # Flask app and routes
│   └── requirements.txt
└── frontend/
    ├── src/
    │   ├── App.jsx               # Upload form and score UI
    │   ├── index.css
    │   └── main.jsx
    ├── index.html
    ├── package.json
    └── vite.config.js
```

## 3. Flow

```mermaid
flowchart LR
    R([Resume file]) --> P[parser.py<br/>PDF / DOCX / TXT]
    J([Job description text]) --> SC
    P --> SC[scorer.py]
    SC --> K[Keyword match]
    SC --> V[Semantic similarity]
    SC --> ST[Structure check]
    K --> O[Weighted score 0-100]
    V --> O
    ST --> O
    O --> F([Score + feedback])
```

1. `utils/parser.py` extracts text from the uploaded resume with pdfplumber or python-docx.
2. `utils/scorer.py` extracts and lemmatises the top job-description keywords and measures how many appear in the resume.
3. It also compares the two texts with spaCy word vectors for a semantic similarity score.
4. A structure check looks for expected sections and contact information, and the three results are combined into one weighted score.

## 4. Design notes

- Keywords are lemmatised so "developing" matches "developed".
- The semantic score uses averaged word vectors, a coarse measure of meaning.

## 5. Known limitations

- The score is a heuristic and is not calibrated against real ATS software.
- Word vectors are a weak measure of semantic similarity.
- English only.
