import pymysql
import sys
from db_utils import get_db_connection

import pymysql

def get_next_available_id():
    """Récupère un ID supprimé dans DeletedIDs, sinon None."""
    conn = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        # Vérifier si un ID supprimé est dispo
        cursor.execute("SELECT id FROM DeletedIDs ORDER BY id ASC LIMIT 1;")
        result = cursor.fetchone()

        if result:
            next_id = result[0]
            # Supprimer cet ID de la table DeletedIDs car on va le réutiliser
            cursor.execute("DELETE FROM DeletedIDs WHERE id = %s;", (next_id,))
            conn.commit()
            print(f"🔍 ID récupéré depuis DeletedIDs : {next_id}")
            return next_id

        print("ℹ️ Aucun ID supprimé disponible.")
        return None

    except pymysql.MySQLError as e:
        print(f"❌ Erreur MySQL : {e}")
        return None

    finally:
        if conn:
            conn.close()


def insert_prompt(prompt_text):
    """Insère un prompt en MySQL en réutilisant les IDs supprimés si possible."""
    conn = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        next_id = get_next_available_id()

        if next_id:
            # Utilisation d'un ID supprimé
            cursor.execute("INSERT INTO UserPrompt (id, prompt) VALUES (%s, %s)", (next_id, prompt_text))
            print(f"✅ Prompt inséré avec ID récupéré : {next_id}")
        else:
            # Auto-incrément normal si aucun ID supprimé n'est disponible
            cursor.execute("INSERT INTO UserPrompt (prompt) VALUES (%s)", (prompt_text,))
            conn.commit()
            cursor.execute("SELECT LAST_INSERT_ID();")  # Récupérer l'ID réellement utilisé
            new_id = cursor.fetchone()[0]
            print(f"✅ Prompt inséré avec ID AUTO : {new_id}")

        conn.commit()

    except pymysql.MySQLError as e:
        print(f"❌ Erreur MySQL lors de l'insertion : {e}")

    finally:
        if conn:
            conn.close()

if __name__ == "__main__":
    # Récupérer l'argument passé en ligne de commande
    if len(sys.argv) > 1:
        prompt_text = ' '.join(sys.argv[1:])  # Récupère tous les arguments après le nom du script
        insert_prompt(prompt_text)
    else:
        print("Veuillez fournir un prompt à insérer.")
