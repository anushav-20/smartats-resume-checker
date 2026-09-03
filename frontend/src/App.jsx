import React, { useState } from "react";
import axios from "axios";

const API = "http://localhost:5000/api";

export default function App() {
  const [file, setFile] = useState(null);
  const [jd, setJd] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const analyze = async () => {
    if (!file || !jd.trim()) {
      setError("Please upload a resume and paste the job description.");
      return;
    }
    setError("");
    setLoading(true);
    setResult(null);

    const formData = new FormData();
    formData.append("resume", file);
    formData.append("job_description", jd);

    try {
      const res = await axios.post(`${API}/analyze`, formData, {
        headers: { "Content-Type": "multipart/form-data" },
      });
      setResult(res.data);
    } catch (e) {
      setError(e.response?.data?.error || "Something went wrong. Try again.");
    } finally {
      setLoading(false);
    }
  };

  const scoreColor = (score) =>
    score >= 80 ? "#10b981" : score >= 60 ? "#f59e0b" : "#ef4444";

  return (
    <div className="app">
      <header>
        <h1>🎯 SmartATS</h1>
        <p>AI-powered resume screening — see how your resume scores against any job description</p>
      </header>

      <div className="upload-panel">
        <div className="field">
          <label>Resume (PDF, DOCX or TXT)</label>
          <input type="file" accept=".pdf,.docx,.txt" onChange={(e) => setFile(e.target.files[0])} />
        </div>
        <div className="field">
          <label>Job Description</label>
          <textarea
            rows={8}
            placeholder="Paste the job description here..."
            value={jd}
            onChange={(e) => setJd(e.target.value)}
          />
        </div>
        {error && <p className="error">{error}</p>}
        <button onClick={analyze} disabled={loading}>
          {loading ? "Analyzing..." : "Analyze Resume"}
        </button>
      </div>

      {result && (
        <div className="results">
          <div className="score-card" style={{ borderColor: scoreColor(result.overall_score) }}>
            <div className="score-circle" style={{ color: scoreColor(result.overall_score) }}>
              {result.overall_score}%
            </div>
            <p>{result.verdict}</p>
          </div>

          <div className="breakdown">
            <div className="metric">
              <span>Keyword Match</span>
              <strong>{result.keyword_match_pct}%</strong>
            </div>
            <div className="metric">
              <span>Semantic Relevance</span>
              <strong>{result.semantic_similarity}%</strong>
            </div>
            <div className="metric">
              <span>Contact Info</span>
              <strong>{result.structure.has_email && result.structure.has_phone ? "Complete" : "Incomplete"}</strong>
            </div>
          </div>

          <div className="keywords-section">
            <div className="keyword-col">
              <h3>✅ Matched Keywords</h3>
              <div className="chips">
                {result.matched_keywords.map((k) => <span key={k} className="chip match">{k}</span>)}
              </div>
            </div>
            <div className="keyword-col">
              <h3>⚠️ Missing Keywords</h3>
              <div className="chips">
                {result.missing_keywords.map((k) => <span key={k} className="chip missing">{k}</span>)}
              </div>
            </div>
          </div>

          {result.structure.sections_missing.length > 0 && (
            <div className="structure-warning">
              <h3>📋 Resume Structure Tips</h3>
              <p>Consider adding clear sections for: {result.structure.sections_missing.join(", ")}</p>
            </div>
          )}
        </div>
      )}
    </div>
  );
}
