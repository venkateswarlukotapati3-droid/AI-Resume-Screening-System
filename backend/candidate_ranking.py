
# Candidate ranking using AI match scores

candidates = [
    {
        "name": "Candidate A",
        "skill_score": 85,
        "text_score": 78
    },
    {
        "name": "Candidate B",
        "skill_score": 72,
        "text_score": 80
    },
    {
        "name": "Candidate C",
        "skill_score": 61,
        "text_score": 55
    },
    {
        "name": "Candidate D",
        "skill_score": 90,
        "text_score": 88
    }
]

# Calculate automatic overall scores
for candidate in candidates:
    candidate["overall_score"] = (
        candidate["skill_score"] * 0.60
        + candidate["text_score"] * 0.40
    )

# Rank candidates by overall score
ranked_candidates = sorted(
    candidates,
    key=lambda candidate: candidate["overall_score"],
    reverse=True
)

# Display results
print("\n===== AI CANDIDATE RANKING =====")

for rank, candidate in enumerate(ranked_candidates, start=1):
    print(
        f"Rank: {rank} | "
        f"Name: {candidate['name']} | "
        f"Overall Score: {candidate['overall_score']:.2f}%"
    )
