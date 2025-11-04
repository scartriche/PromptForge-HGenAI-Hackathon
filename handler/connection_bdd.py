import pymysql

def get_db_connection():
    try:
        connection = pymysql.connect(
            host='ls-5394f1858646f71d6d9b74d93289492fe9492c04.cl8oaquki8m1.us-west-2.rds.amazonaws.com',
            port=3306,
            user='dbmasteruser',
            password='12345678',
            database='LePrompt'
        )
        print("Connexion réussie à la base de données.")
        return connection
    except pymysql.MySQLError as e:
        print(f"Erreur lors de la connexion à la base de données : {e}")
        return None

def show_tables():
    connection = get_db_connection()
    if connection:
        try:
            with connection.cursor() as cursor:
                cursor.execute("SHOW TABLES")
                tables = cursor.fetchall()
                if tables:
                    print("Tables présentes dans la base de données :")
                    for table in tables:
                        print(table[0])
                else:
                    print("Aucune table trouvée.")
        except pymysql.MySQLError as e:
            print(f"Erreur lors de la récupération des tables : {e}")
        finally:
            connection.close()
    else:
        print("Impossible de se connecter à la base de données.")

def get_all_userprompts():
    connection = get_db_connection()
    if connection is None:
        print("Impossible de se connecter à la base de données.")
        return

    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM UserPrompt")
            rows = cursor.fetchall()
            
            if rows:
                print("Données de la table UserPrompt :")
                for row in rows:
                    print(row)
            else:
                print("La table UserPrompt est vide.")

    except pymysql.MySQLError as e:
        print(f"Erreur lors de la récupération des données : {e}")

    finally:
        connection.close()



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

def lambda_handler(event, context):

    #connection = get_db_connection()
    connection = show_tables()
    connection = get_all_userprompts()
