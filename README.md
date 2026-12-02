# SmartATS — AI Resume Screening and ATS Score Checker

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) ![spaCy](https://img.shields.io/badge/spaCy-09A3D5?logo=spacy&logoColor=white) ![Flask](https://img.shields.io/badge/Flask-000000?logo=flask&logoColor=white) ![React](https://img.shields.io/badge/React-61DAFB?logo=react&logoColor=white)

SmartATS scores how well a resume matches a job description, similar to a real Applicant Tracking System, using NLP keyword extraction and semantic similarity, then gives concrete feedback on what to fix.

> **Stack:** Python · spaCy · pdfplumber · python-docx · Flask · React · Vite

---

## Contents

- [Why I built this](#why-i-built-this)
- [Screenshots](#screenshots)
- [Features](#features)
- [How it works](#how-it-works)
- [Quick start](#quick-start)
- [API](#api)
- [Scripts](#scripts)
- [Project structure](#project-structure)
- [Architecture](#architecture)
- [Testing](#testing)
- [Security](#security)
- [Deployment](#deployment)
- [Configuration](#configuration)
- [Extending the project](#extending-the-project)
- [Future improvements](#future-improvements)
- [Further documentation](#further-documentation)

---

## Why I built this

The problem this project addresses, and the approach it takes:

- **Two scores:** keyword overlap with the job description, and semantic similarity from spaCy word vectors.
- **Structure check:** flags missing sections and missing contact details.
- **Plain-language verdict:** one weighted 0 to 100 score with an explanation.

## Screenshots

| Real ATS score breakdown for a sample resume |
| --- |
| ![Real ATS score breakdown for a sample resume](images/ats_score_breakdown.png) |

The chart is real output from the scorer on a sample resume against a matching job description.

## Features

| Area | What it does |
| --- | --- |
| **Inputs** | Resume upload (PDF, DOCX or TXT) and a pasted job description |
| **Keyword match** | Top keywords from the job description (spaCy lemmatisation) checked against the resume |
| **Semantic similarity** | Resume and job description compared with spaCy word vectors |
| **Structure check** | Flags missing sections and missing contact information |
| **Overall score** | Weighted ATS score (0 to 100) with a plain-language verdict |

## How it works

The resume is parsed to text, then scored three ways and combined.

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

## Quick start

Requires **Python 3** and **Node.js**.

### Backend

```bash
cd backend
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
python -m spacy download en_core_web_md   # one-time: the model used for word vectors
python app.py
```

Server runs on `http://localhost:5000`.

### Frontend

```bash
cd frontend
npm install
npm run dev
```

App runs on `http://localhost:5173`.

## API

Base URL `http://localhost:5000`.

| Method | Endpoint | Description |
| --- | --- | --- |
| POST | `/api/analyze` | Multipart form with a `resume` file and `job_description` text. Returns the score JSON |
| GET | `/api/health` | Health check |

## Scripts

| Command | Description |
| --- | --- |
| `python app.py` (in `backend/`) | Start the Flask API on port 5000 |
| `npm run dev` (in `frontend/`) | Start the Vite dev server with hot reload on port 5173 |
| `npm run build` (in `frontend/`) | Production build of the frontend into `frontend/dist/` |
| `npm run preview` (in `frontend/`) | Serve the production build locally |
| `python -m spacy download en_core_web_md` | One-time download of the spaCy model |

## Project structure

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

## Architecture

- `utils/parser.py` and `utils/scorer.py` are independent of Flask.
- The three score components are computed separately and combined with fixed weights.
- Uploads are limited to 5 MB.

More detail in [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md).

## Testing

There are **no automated tests yet**. The project was checked by running it and exercising the endpoints by hand. `utils/scorer.py` is kept free of Flask code so it can be unit tested directly with pytest; adding that test suite is the first item under [Future improvements](#future-improvements).

## Security

This project is a portfolio demo. What the code does and does not do:

- There is **no authentication**: every endpoint is open to anyone who can reach the server. It is a local demo, not a hardened service.
- `app.run(debug=True)` is used, which exposes the Werkzeug debugger. Never run it that way on a reachable host; use a production WSGI server instead.
- CORS is enabled for all origins (`CORS(app)`).
- Uploads are capped at **5 MB** with `MAX_CONTENT_LENGTH`.
- Resumes contain personal data. Nothing is encrypted or access-controlled, so do not run this on real candidates' data in a shared environment.

## Deployment

Not deployed anywhere. It runs locally with the Flask development server and the Vite dev server (see [Quick start](#quick-start)). For a real deployment I would serve the API with a production WSGI server (for example gunicorn) behind a reverse proxy, build the frontend with `npm run build`, set an explicit CORS allow-list, turn off debug mode and add authentication. The roadmap targets Elastic Beanstalk; that has not been done.

## Configuration

There are no environment variables. The spaCy model (`en_core_web_md`), score weights, upload limit (5 MB) and port are set in the backend code.

## Extending the project

- **Different weights:** edit the weighting in `utils/scorer.py`.
- **Another file type:** add a branch in `utils/parser.py`.
- **Better semantics:** replace the spaCy vector comparison with a sentence-embedding model.

## Future improvements

What I'd build next, roughly in priority order:

1. Unit tests with sample resumes and job descriptions as fixtures.
2. Bulk screening (recruiter mode).
3. Section-by-section rewrite suggestions using an LLM.
4. Deployment on AWS Elastic Beanstalk.

## Further documentation

- [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md): modules, data flow and the reasoning behind the main pieces
- [`CONTRIBUTING.md`](CONTRIBUTING.md): workflow, conventions and the pull request checklist
- [`CHANGELOG.md`](CHANGELOG.md)

---

Built by Anusha V · https://www.linkedin.com/in/anushav20
