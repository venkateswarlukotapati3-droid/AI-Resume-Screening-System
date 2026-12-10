
from skill_extractor import extract_skills


def match_resume_to_job(resume_text, job_description):

    # Extract skills from resume
    resume_skills = extract_skills(resume_text)

    # Extract skills from job description
    required_skills = extract_skills(job_description)

    # Find matching skills
    matched_skills = [
        skill for skill in required_skills
        if skill in resume_skills
    ]

    # Find missing skills
    missing_skills = [
        skill for skill in required_skills
        if skill not in resume_skills
    ]

    # Calculate match percentage
    if len(required_skills) == 0:
        match_percentage = 0
    else:
        match_percentage = (
            len(matched_skills) / len(required_skills)
        ) * 100

    return {
        "resume_skills": resume_skills,
        "required_skills": required_skills,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "match_percentage": round(match_percentage, 2)
    }


# Testing example
if __name__ == "__main__":

    resume = """
    Python JavaScript React Node.js
    Express.js MySQL HTML CSS
    """

    job = """
    Python JavaScript React Node.js
    MySQL Flask Django
    """

    result = match_resume_to_job(resume, job)

    print("\n===== AI JOB MATCHING RESULT =====")
    print("Resume Skills:", result["resume_skills"])
    print("Required Skills:", result["required_skills"])
    print("Matched Skills:", result["matched_skills"])
    print("Missing Skills:", result["missing_skills"])
    print("Match Percentage:", result["match_percentage"], "%")
