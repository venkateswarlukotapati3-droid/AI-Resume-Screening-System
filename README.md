# AI Resume Screening System

An AI-powered resume screening application that extracts skills from PDF resumes, compares them with job descriptions, calculates skill match percentages, and ranks candidates.

## Features

- Upload resumes in PDF format.
- Extract text from resumes.
- Automatically identify technical skills.
- Compare resume skills with job requirements.
- Calculate skill match percentage.
- Display matched and missing skills.
- Store candidate details in MySQL.
- Rank candidates based on match scores.
- React-based user interface.

## Technologies Used

**Frontend:** React.js, Vite, HTML, CSS, JavaScript

**Backend:** Python, Flask, REST API

**Database:** MySQL

**Libraries:** PyMuPDF, mysql-connector-python, python-dotenv

## Project Structure

```text
AI-Resume-Screening-System/
├── backend/
│   ├── app.py
│   ├── skill_extractor.py
│   ├── job_matcher.py
│   ├── db_config.py
│   └── candidate_ranker.py
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   └── main.jsx
│   └── package.json
│
└── README.md
```

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/venkateswarlukotapati3-droid/AI-Resume-Screening-System.git
```

### 2. Run the Backend

```bash
cd backend
python -m venv venv
```

Activate the virtual environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Install the required Python packages:

```bash
pip install flask flask-cors pymupdf mysql-connector-python python-dotenv
```

Configure your MySQL database and create a `.env` file using your own database credentials.

Start Flask:

```bash
python app.py
```

### 3. Run the Frontend

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Open the local URL displayed by Vite in your browser.

## Database

Database name: `ai_resume_db`

Table name: `candidates`

## Future Improvements

- Machine learning-based resume ranking.
- More advanced skill extraction using NLP.
- Admin dashboard.
- Support for additional resume formats.

## Author

B.Tech Information Technology Student

**Project:** AI Resume Screening System