import pymysql
from db_utils import get_db_connection

def create_database():
    connection = get_db_connection()
    if connection is None:
        return

    cursor = connection.cursor()

    # Créer la base de données si elle n'existe pas
    cursor.execute("""CREATE DATABASE IF NOT EXISTS LePrompt""")
    
    # Sélectionner la base de données
    cursor.execute("""USE LePrompt""")

    # Créer la table UserPrompt
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS UserPrompt (
        id INT AUTO_INCREMENT PRIMARY KEY,
        prompt TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS DeletedIDs (
        id INT PRIMARY KEY
    )"""
    )


    # Créer la table Mutant
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Mutant (
        id INT AUTO_INCREMENT PRIMARY KEY,
        parent_id INT,
        prompt_mutant TEXT,
        current_user_grade FLOAT,
        current_user_feedback TEXT,
        current_agent_grade FLOAT,
        current_agent_feedback TEXT,
        FOREIGN KEY (parent_id) REFERENCES UserPrompt(id)
    )
    """)

    # Créer la table Final
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Final (
        id INT AUTO_INCREMENT PRIMARY KEY,
        parent_id INT,
        final_prompt TEXT,
        final_example TEXT,
        final_context TEXT,
        final_personna TEXT,
        final_user_grade FLOAT,
        final_user_feedback TEXT,
        final_agent_grade FLOAT,
        final_agent_feedback TEXT,
        FOREIGN KEY (parent_id) REFERENCES UserPrompt(id)
    )
    """)

    connection.commit()  # Utiliser 'connection' ici, pas 'conn'
    connection.close()   # Utiliser 'connection' ici, pas 'conn'

if __name__ == "__main__":
    create_database()
