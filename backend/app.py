
from flask import Flask, jsonify, request
from flask_cors import CORS
import pymupdf
import os
from werkzeug.utils import secure_filename

from job_matcher import match_resume_to_job
from db_config import get_db_connection


app = Flask(__name__)
CORS(app)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# ==================================
# HOME ROUTE
# ==================================
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "status": "success",
        "message": "AI Resume Screening System is running!"
    })


# ==================================
# HEALTH CHECK
# ==================================
@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "backend": "Flask"
    })


# ==================================
# UPLOAD AND ANALYZE RESUME
# ==================================
@app.route("/upload-resume", methods=["POST"])
def upload_resume():

    connection = None
    cursor = None

    try:
        # Check resume file
        if "resume" not in request.files:
            return jsonify({
                "error": "No resume provided"
            }), 400

        file = request.files["resume"]

        if file.filename == "":
            return jsonify({
                "error": "No file selected"
            }), 400

        if not file.filename.lower().endswith(".pdf"):
            return jsonify({
                "error": "Only PDF files allowed"
            }), 400

        # Get job description
        job_description = request.form.get(
            "job_description", ""
        ).strip()

        if not job_description:
            return jsonify({
                "error": "Job description is required"
            }), 400

        # Save PDF
        filename = secure_filename(file.filename)
        filepath = os.path.join(UPLOAD_FOLDER, filename)

        file.save(filepath)

        # Extract PDF text
        document = pymupdf.open(filepath)
        extracted_text = ""

        for page in document:
            extracted_text += page.get_text()

        document.close()

        # Match resume with job description
        result = match_resume_to_job(
            extracted_text,
            job_description
        )

        # Connect to MySQL
        connection = get_db_connection()
        cursor = connection.cursor()

        # Save candidate information
        query = """
        INSERT INTO candidates
        (filename, extracted_text, extracted_skills, skill_match_score)
        VALUES (%s, %s, %s, %s)
        """

        values = (
            filename,
            extracted_text,
            ", ".join(result["resume_skills"]),
            result["match_percentage"]
        )

        cursor.execute(query, values)
        connection.commit()

        candidate_id = cursor.lastrowid

        print("Candidate saved successfully!")
        print("Candidate ID:", candidate_id)

        # Return results
        return jsonify({
            "status": "success",
            "candidate_id": candidate_id,
            "filename": filename,
            "extracted_text": extracted_text,
            "extracted_skills": result["resume_skills"],
            "required_skills": result["required_skills"],
            "matched_skills": result["matched_skills"],
            "missing_skills": result["missing_skills"],
            "match_percentage": result["match_percentage"]
        })

    except Exception as error:
        print("Error:", error)

        return jsonify({
            "status": "error",
            "message": str(error)
        }), 500

    finally:
        if cursor is not None:
            cursor.close()

        if connection is not None and connection.is_connected():
            connection.close()


# ==================================
# GET ALL RANKED CANDIDATES
# ==================================
@app.route("/candidates", methods=["GET"])
def get_candidates():

    connection = None
    cursor = None

    try:
        # Connect to MySQL
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        # Fetch candidates by highest score
        query = """
        SELECT
            id,
            filename,
            skill_match_score,
            created_at
        FROM candidates
        ORDER BY skill_match_score DESC
        """

        cursor.execute(query)
        candidates = cursor.fetchall()

        return jsonify({
            "status": "success",
            "candidates": candidates
        })

    except Exception as error:
        print("Error:", error)

        return jsonify({
            "status": "error",
            "message": str(error)
        }), 500

    finally:
        if cursor is not None:
            cursor.close()

        if connection is not None and connection.is_connected():
            connection.close()


# ==================================
# RUN FLASK SERVER
# ==================================
if __name__ == "__main__":
    app.run(debug=True, port=5000)
