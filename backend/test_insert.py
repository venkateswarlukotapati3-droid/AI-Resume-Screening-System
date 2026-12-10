
from db_config import get_db_connection

connection = get_db_connection()
cursor = connection.cursor()

query = """
INSERT INTO candidates
(filename, extracted_text, extracted_skills,
 skill_match_score, text_similarity_score, overall_score)
VALUES (%s, %s, %s, %s, %s, %s)
"""

values = (
    "sample_resume.pdf",
    "Python developer with React and MySQL skills",
    "Python, React, MySQL",
    85.00,
    78.00,
    82.20
)

cursor.execute(query, values)
connection.commit()

print("Candidate saved successfully!")
print("Candidate ID:", cursor.lastrowid)

cursor.close()
connection.close()
