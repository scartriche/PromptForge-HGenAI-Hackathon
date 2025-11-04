import json
import pymysql
from insert_prompt import insert_prompt
from export_db import export_db_to_json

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


def findindb():
    #connection = get_db_connection()
    connection = show_tables()
    if connection is None:
        return "Database connection failed"
    
    cursor = connection.cursor()
    cursor.execute("SELECT prompt FROM UserPrompt")
    result = cursor.fetchall()
    connection.close()
    
    # Process results if needed and return
    return result

def lambda_handler(event, context):
    function_value = event.get('function', 'No function found')

    print("event:", event)

    res = "bob aime les chats"

    if function_value == "GET-prompt":
        # Get Method
        print("In get")
        # for item in res:
        #     if item["name"] == "statesCode":
        #         item["value"] = 201
        #     if item["name"] == "res":
        export_db_to_json()
                

    elif function_value == "POST-prompt":
        # POST Method
        print("In post")
        value = event.get('parameters', [{}])[0].get('value', 'No value found')

        print(value)

        annotation_value = next((param['value'] for param in event.get('parameters', []) if param.get('name') == 'Mutant'), 'No Mutant found')

        input_text = event.get('inputText', 'No inputText')

        # if annotation_value == 'No Mutant found':
        #     # for item in res:
        #     #     if item["name"] == "statesCode":
        #     #         item["value"] = 501
        #     #     if item["name"] == "res":
        #     #         item["type"] = "string"
        #     #         item["value"] = "Mutant not found"
        # else:
        insert_prompt(input_text)
        # for item in res:
        #     if item["name"] == "statesCode":
        #         item["value"] = 200
        #     if item["name"] == "res":
        #         item["type"] = "string"
        #         item["value"] = "Post works"

        print("Function:", function_value)
        print("Annotation Prompt Value:", annotation_value)

    response_body = {
        'TEXT': {
            'body': res
        }
    }
    
    function_response = {
        'actionGroup': event['actionGroup'],
        'function': event['function'],
        'functionResponse': {
            'responseBody': response_body
        }
    }
    
    session_attributes = event['sessionAttributes']
    prompt_session_attributes = event['promptSessionAttributes']
    
    action_response = {
        'messageVersion': '1.0', 
        'response': function_response,
        'sessionAttributes': session_attributes,
        'promptSessionAttributes': prompt_session_attributes
    }
        
    return action_response
