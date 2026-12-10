
from db_config import get_db_connection


def rank_candidates():

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    query = """
    SELECT id, filename, skill_match_score
    FROM candidates
    ORDER BY skill_match_score DESC
    """

    cursor.execute(query)
    candidates = cursor.fetchall()

    print("\n===== CANDIDATE RANKING =====")

    for rank, candidate in enumerate(candidates, start=1):
        print(
            f"Rank: {rank} | "
            f"Candidate ID: {candidate['id']} | "
            f"Name: {candidate['filename']} | "
            f"Score: {candidate['skill_match_score']}%"
        )

    cursor.close()
    connection.close()


if __name__ == "__main__":
    rank_candidates()
