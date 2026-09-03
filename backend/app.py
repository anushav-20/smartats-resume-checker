"""SmartATS - AI Resume Screening & ATS Score Checker (Flask backend)"""
from flask import Flask, request, jsonify
from flask_cors import CORS
import os

from utils.parser import extract_text
from utils.scorer import compute_ats_score

app = Flask(__name__)
CORS(app)

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024


@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})


@app.route("/api/analyze", methods=["POST"])
def analyze():
    if "resume" not in request.files:
        return jsonify({"error": "No resume file uploaded"}), 400

    resume_file = request.files["resume"]
    job_description = request.form.get("job_description", "")

    if not job_description.strip():
        return jsonify({"error": "Job description is required"}), 400

    filename = resume_file.filename
    ext = filename.rsplit(".", 1)[-1].lower() if "." in filename else ""
    if ext not in ("pdf", "docx", "txt"):
        return jsonify({"error": "Only PDF, DOCX or TXT files are supported"}), 400

    filepath = os.path.join(UPLOAD_DIR, filename)
    resume_file.save(filepath)

    try:
        resume_text = extract_text(filepath, ext)
        result = compute_ats_score(resume_text, job_description)
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if os.path.exists(filepath):
            os.remove(filepath)


if __name__ == "__main__":
    app.run(debug=True, port=5000)
