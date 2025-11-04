import pymysql
from db_utils import get_db_connection

def fetch_prompts():
    connection = get_db_connection()
    if connection is None:
        return

    cursor = connection.cursor()

    try:
        cursor.execute("""
        SELECT UP.id, UP.prompt, 
            M.id AS mutant_id, M.parent_id AS mutant_parent_id, M.prompt_mutant, M.current_user_grade, M.current_user_feedback, M.current_agent_grade, M.current_agent_feedback,
            F.id AS final_id, F.parent_id AS final_parent_id, F.final_prompt, F.final_context, F.final_personna, F.final_user_grade, F.final_user_feedback, F.final_agent_grade, F.final_agent_feedback
        FROM UserPrompt AS UP
        LEFT JOIN Mutant AS M ON UP.id = M.parent_id
        LEFT JOIN Final AS F ON UP.id = F.parent_id
        """)

        rows = cursor.fetchall()

        for row in rows:
            print(row)

    except pymysql.MySQLError as e:
        print(f"Erreur lors de la récupération des prompts : {e}")
    finally:
        connection.close()

if __name__ == "__main__":
    fetch_prompts()
