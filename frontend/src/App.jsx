
import { useState } from "react";
import "./App.css";

function App() {
  const [resume, setResume] = useState(null);
  const [jobDescription, setJobDescription] = useState("");
  const [result, setResult] = useState(null);
  const [candidates, setCandidates] = useState([]);
  const [loading, setLoading] = useState(false);

  // Load candidate rankings
  async function loadCandidates() {
    try {
      const response = await fetch(
        "http://127.0.0.1:5000/candidates"
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.message || "Could not load candidates");
      }

      setCandidates(data.candidates || []);

    } catch (error) {
      alert(error.message);
    }
  }

  // Upload and analyze resume
  async function analyzeResume() {
    if (!resume || !jobDescription.trim()) return;

    const formData = new FormData();
    formData.append("resume", resume);
    formData.append("job_description", jobDescription);

    try {
      setLoading(true);
      setResult(null);

      const response = await fetch(
        "http://127.0.0.1:5000/upload-resume",
        {
          method: "POST",
          body: formData
        }
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.error || data.message || "Upload failed");
      }

      setResult(data);

      // Refresh rankings after successful upload
      await loadCandidates();

    } catch (error) {
      alert(error.message);
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="app">

      <header className="header">
        <h2>AI Resume Screening System</h2>
        <p>Smart Resume Analysis & Candidate Ranking</p>
      </header>

      <main className="container">

        <h1>Resume Screening Dashboard</h1>
        <p>Upload resumes and analyze candidate skills using AI.</p>

        {/* Resume Upload */}
        <section className="card">
          <h2>Upload Resume</h2>

          <input
            type="file"
            accept=".pdf"
            onChange={(event) => {
              setResume(event.target.files[0] || null);
              setResult(null);
            }}
          />

          {resume && <p>Selected: {resume.name}</p>}
        </section>

        {/* Job Description */}
        <section className="card">
          <h2>Job Description</h2>

          <textarea
            placeholder="Enter job description here..."
            value={jobDescription}
            onChange={(event) =>
              setJobDescription(event.target.value)
            }
          />
        </section>

        <button
          className="analyze-button"
          onClick={analyzeResume}
          disabled={!resume || !jobDescription.trim() || loading}
        >
          {loading ? "Analyzing..." : "Analyze Resume"}
        </button>

        {/* Analysis Result */}
        {result && (
          <section className="card">
            <h2>AI Resume Analysis Result</h2>

            <p><strong>File:</strong> {result.filename}</p>

            <h3>
              Match Percentage: {result.match_percentage ?? 0}%
            </h3>

            <p><strong>Resume Skills:</strong></p>
            <p>{(result.extracted_skills || []).join(", ") || "None"}</p>

            <p><strong>Required Skills:</strong></p>
            <p>{(result.required_skills || []).join(", ") || "None"}</p>

            <p><strong>Matched Skills:</strong></p>
            <p>{(result.matched_skills || []).join(", ") || "None"}</p>

            <p><strong>Missing Skills:</strong></p>
            <p>{(result.missing_skills || []).join(", ") || "None"}</p>

            <p><strong>Status:</strong> {result.status}</p>
          </section>
        )}

        {/* Candidate Rankings */}
        <section className="card">
          <h2>Candidate Rankings</h2>

          <button
            className="analyze-button"
            onClick={loadCandidates}
          >
            Refresh Rankings
          </button>

          <div style={{ overflowX: "auto" }}>
            <table>
              <thead>
                <tr>
                  <th>Rank</th>
                  <th>Candidate ID</th>
                  <th>Resume Name</th>
                  <th>Match Score</th>
                </tr>
              </thead>

              <tbody>
                {candidates.map((candidate, index) => (
                  <tr key={candidate.id}>
                    <td>{index + 1}</td>
                    <td>{candidate.id}</td>
                    <td>{candidate.filename}</td>
                    <td>{candidate.skill_match_score}%</td>
                  </tr>
                ))}

                {candidates.length === 0 && (
                  <tr>
                    <td colSpan="4">
                      Click Refresh Rankings to load candidates.
                    </td>
                  </tr>
                )}
              </tbody>
            </table>
          </div>
        </section>

      </main>
    </div>
  );
}

export default App;
