import pymysql
import sys
from db_utils import get_db_connection

def insert_mutant(parent_id, prompt_mutant, current_user_grade, current_user_feedback, current_agent_grade, current_agent_feedback):
    connection = get_db_connection()
    if connection is None:
        return

    cursor = connection.cursor()

    try:
        cursor.execute("""
        INSERT INTO Mutant (parent_id, prompt_mutant, current_user_grade, current_user_feedback, current_agent_grade, current_agent_feedback) 
        VALUES (%s, %s, %s, %s, %s, %s)
        """, (parent_id, prompt_mutant, current_user_grade, current_user_feedback, current_agent_grade, current_agent_feedback))

        connection.commit()
        print("Données insérées avec succès.")
    except pymysql.MySQLError as e:
        print(f"Erreur lors de l'insertion des données : {e}")
    finally:
        connection.close()

if __name__ == "__main__":
    if len(sys.argv) == 7:
        try:
            parent_id = int(sys.argv[1])  # Convertir en entier

            # Remplace "None" par None en Python pour les valeurs NULL en base
            prompt_mutant = None if sys.argv[2] == "None" else sys.argv[2]
            current_user_grade = None if sys.argv[3] == "None" else float(sys.argv[3])
            current_user_feedback = None if sys.argv[4] == "None" else sys.argv[4]
            current_agent_grade = None if sys.argv[5] == "None" else float(sys.argv[5])
            current_agent_feedback = None if sys.argv[6] == "None" else sys.argv[6]

            insert_mutant(parent_id, prompt_mutant, current_user_grade, current_user_feedback, current_agent_grade, current_agent_feedback)

        except ValueError:
            print("❌ Erreur : Vérifiez le format des données (int, float, text)")
    else:
        print("⚠️ Veuillez fournir 6 arguments : parent_id, prompt_mutant, current_user_grade, current_user_feedback, current_agent_grade, current_agent_feedback.")
