# SmartATS - AI Resume Screening & ATS Score Checker

An AI-powered tool that scores how well a resume matches a job description -
similar to real Applicant Tracking Systems (ATS) - using NLP keyword extraction
and semantic similarity, then gives concrete feedback on what to fix.

**Tech Stack:** Flask, spaCy (NLP), pdfplumber, python-docx, React.js, Axios

## Features
- Upload a resume (PDF / DOCX / TXT) and paste any job description
- **Keyword match score** - extracts top keywords from the JD using spaCy lemmatization and checks overlap with the resume
- **Semantic similarity score** - compares resume and JD meaning using spaCy word vectors
- **Resume structure check** - flags missing sections and missing contact info
- Weighted overall ATS score (0-100) with a plain-language verdict

## Sample Output

The chart below is real output from the scorer, run on a sample resume against
a matching job description (not a mockup):

![Real ATS score breakdown](images/ats_score_breakdown.png)

## Screenshots

Add your own screenshots here once you run the app locally - for example,
the main dashboard view and one key interaction (e.g. a completed action or
a filled-in result). Save images under an `images/` folder and reference them
like: `![Dashboard](images/dashboard.png)`

## Getting Started

### Backend
```bash
cd backend
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
python -m spacy download en_core_web_md
python app.py
```
Server runs on `http://localhost:5000`

### Frontend
```bash
cd frontend
npm install
npm run dev
```
App runs on `http://localhost:5173`

## API
| Method | Endpoint | Description |
|--------|-----------------|------------------------------------------------|
| POST | `/api/analyze` | multipart form: `resume` file + `job_description` text returns score JSON |
| GET | `/api/health` | Health check |

## Roadmap
- [ ] Support for bulk resume screening (recruiter mode)
- [ ] Section-by-section rewrite suggestions using an LLM
- [ ] Deploy backend on AWS Elastic Beanstalk

---
Built by **Anusha V** - [LinkedIn](https://www.linkedin.com/in/anushav20)
