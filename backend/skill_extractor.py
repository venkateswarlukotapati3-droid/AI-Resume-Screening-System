
# List of technical skills
TECHNICAL_SKILLS = [
    "Python",
    "JavaScript",
    "Java",
    "React",
    "Node.js",
    "Express.js",
    "MySQL",
    "HTML",
    "CSS",
    "Bootstrap",
    "REST APIs",
    "MongoDB",
    "Flask",
    "Django",
    "Machine Learning"
]

# Function to extract skills
def extract_skills(resume_text):

    found_skills = []

    text = resume_text.lower()

    for skill in TECHNICAL_SKILLS:

        if skill.lower() in text:
            found_skills.append(skill)

    return found_skills


# Test the function
sample_resume = """
I know Python, JavaScript, React, MySQL,
Node.js, Express.js and HTML.
"""

result = extract_skills(sample_resume)

print("Extracted Skills:")
print(result)
