import pymysql
import sys
from db_utils import get_db_connection

def delete_prompt(prompt_id):
    """Supprime un prompt et stocke son ID pour réutilisation."""
    conn = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        # Vérifier si l'ID existe avant suppression
        cursor.execute("SELECT id FROM UserPrompt WHERE id = %s;", (prompt_id,))
        result = cursor.fetchone()

        if not result:
            print(f"❌ Aucun prompt trouvé avec l'ID {prompt_id}.")
            return

        # Supprimer les dépendances dans la table Final
        cursor.execute("DELETE FROM Final WHERE parent_id = %s;", (prompt_id,))

        # Supprimer les dépendances dans la table Mutant
        cursor.execute("DELETE FROM Mutant WHERE parent_id = %s;", (prompt_id,))

        # Stocker l'ID supprimé pour réutilisation
        cursor.execute("INSERT INTO DeletedIDs (id) VALUES (%s);", (prompt_id,))
        
        # Supprimer le prompt dans UserPrompt
        cursor.execute("DELETE FROM UserPrompt WHERE id = %s;", (prompt_id,))
        
        conn.commit()
        print(f"🗑️ Prompt #{prompt_id} supprimé et ajouté à DeletedIDs.")

    except pymysql.MySQLError as e:
        print(f"❌ Erreur MySQL lors de la suppression : {e}")

    finally:
        if conn:
            conn.close()

def delete_all_prompts():
    """Supprime toutes les entrées de la table UserPrompt et réinitialise l'auto-incrément."""
    conn = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        # Supprimer toutes les entrées dans Mutant et Final avant de vider UserPrompt
        cursor.execute("DELETE FROM Mutant;")
        cursor.execute("DELETE FROM Final;")
        
        # Supprimer toutes les entrées de UserPrompt
        cursor.execute("DELETE FROM UserPrompt;")
        
        # Réinitialiser l'auto-incrément
        cursor.execute("ALTER TABLE UserPrompt AUTO_INCREMENT = 1;")

        # Vider aussi la table DeletedIDs
        cursor.execute("DELETE FROM DeletedIDs;")

        conn.commit()
        print("🗑️ Toutes les entrées ont été supprimées. Auto-incrément réinitialisé.")

    except Exception as e:
        print(f"❌ Erreur lors de la suppression totale : {e}")

    finally:
        if conn:
            conn.close()

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("⚠️ Usage: python delete_prompt.py <id1> <id2> ... ou -1 pour tout supprimer")
        sys.exit(1)

    try:
        # Convertir tous les arguments en entiers
        prompt_ids = [int(arg) for arg in sys.argv[1:]]

        if -1 in prompt_ids:
            print("⚠️ Suppression de TOUTES les entrées de la base...")
            delete_all_prompts()
            print("✅ Suppression totale terminée.")
        else:
            for prompt_id in prompt_ids:
                print(f"🗑️ Suppression du prompt avec ID {prompt_id}...")
                delete_prompt(prompt_id)
                print(f"✅ Suppression de l'ID {prompt_id} terminée.")

    except ValueError:
        print("❌ Erreur : Tous les IDs doivent être des nombres entiers.")
