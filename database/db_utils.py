import pymysql

def get_db_connection():
    """Établit une connexion avec la base de données MySQL."""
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
