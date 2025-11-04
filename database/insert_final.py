import pymysql
import sys
from db_utils import get_db_connection

def insert_final(parent_id, final_user_grade, final_user_feedback, final_agent_grade, final_agent_feedback):
    # Connexion à la base de données
    conn = get_db_connection()
    if conn is None:
        return

    cursor = conn.cursor()

    try:
        # Vérifier si l'ID parent existe déjà dans la table Final
        cursor.execute("SELECT id FROM Final WHERE parent_id = %s", (parent_id,))
        result = cursor.fetchone()

        if result:
            print(f"❌ Un enregistrement existe déjà pour l'ID parent {parent_id}. L'insertion échoue pour éviter les doublons.")
            conn.close()
            return

        # Gestion des valeurs 'None' correctement
        final_user_grade = None if final_user_grade == "None" or final_user_grade == "" else float(final_user_grade)
        final_user_feedback = None if final_user_feedback == "None" or final_user_feedback == "" else final_user_feedback
        final_agent_grade = None if final_agent_grade == "None" or final_agent_grade == "" else float(final_agent_grade)
        final_agent_feedback = None if final_agent_feedback == "None" or final_agent_feedback == "" else final_agent_feedback

        # Si l'ID n'existe pas, insérer les données dans Final
        cursor.execute("""
        INSERT INTO Final (parent_id, final_user_grade, final_user_feedback, final_agent_grade, final_agent_feedback) 
        VALUES (%s, %s, %s, %s, %s)
        """, (parent_id, final_user_grade, final_user_feedback, final_agent_grade, final_agent_feedback))

        conn.commit()
        print(f"✅ Données insérées avec succès dans Final pour le prompt #{parent_id}.")
    except pymysql.MySQLError as e:
        print(f"❌ Erreur lors de l'insertion des données : {e}")
    finally:
        conn.close()

if __name__ == "__main__":
    # Vérifier que le bon nombre d'arguments est passé
    if len(sys.argv) == 6:
        try:
            parent_id = int(sys.argv[1])  # Convertir en entier
            final_user_grade = float(sys.argv[2])  # Convertir en flottant
            final_user_feedback = sys.argv[3]  # Texte
            final_agent_grade = float(sys.argv[4])  # Convertir en flottant
            final_agent_feedback = sys.argv[5]  # Texte

            insert_final(parent_id, final_user_grade, final_user_feedback, final_agent_grade, final_agent_feedback)
        except ValueError:
            print("❌ Erreur de format des données. Assurez-vous que les données sont dans le bon format.")
    else:
        print("⚠️ Usage : python insert_final.py <parent_id> <final_user_grade> <final_user_feedback> <final_agent_grade> <final_agent_feedback>")
