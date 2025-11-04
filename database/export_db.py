import pymysql
import json
from datetime import datetime
from db_utils import get_db_connection

def convert_datetime(obj):
    """Convertit les objets datetime en chaînes formatées."""
    if isinstance(obj, datetime):
        return obj.isoformat()  # Convertir en format ISO 8601
    raise TypeError(f"Type {obj.__class__.__name__} non sérialisable")

def export_db_to_json(db_name="LePrompt", output_file="database.json"):
    """Exporte les tables UserPrompt, Mutant, et Final en JSON depuis MySQL."""
    connection = get_db_connection()
    if not connection:
        print("❌ Impossible de se connecter à la base de données.")
        return

    data = {}

    try:
        with connection.cursor() as cursor:
            # Exporter UserPrompt
            cursor.execute("SELECT * FROM UserPrompt")
            columns = [desc[0] for desc in cursor.description]  # Récupère les noms de colonnes
            data["UserPrompt"] = [dict(zip(columns, row)) for row in cursor.fetchall()]

            # Exporter Mutant
            cursor.execute("SELECT * FROM Mutant")
            columns = [desc[0] for desc in cursor.description]
            data["Mutant"] = [dict(zip(columns, row)) for row in cursor.fetchall()]

            # Exporter Final
            cursor.execute("SELECT * FROM Final")
            columns = [desc[0] for desc in cursor.description]
            data["Final"] = [dict(zip(columns, row)) for row in cursor.fetchall()]

        # Sauvegarde en fichier JSON
        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False, default=convert_datetime)

        print(f"✅ Base exportée dans {output_file} !")

    except pymysql.MySQLError as e:
        print(f"❌ Erreur MySQL : {e}")

    finally:
        connection.close()

if __name__ == "__main__":
    export_db_to_json()
