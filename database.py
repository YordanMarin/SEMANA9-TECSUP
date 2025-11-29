# instalar la libreria de conector de mysql
#pip install mysql-connector-python
#OPCIÓN 2 SINO FUNCIONA
#python -m pip install mysql-connector-python

import mysql.connector
from mysql.connector import Error

def get_db_connection():
    """
    Intenta conectar a la base de datos y devuelve el objeto conexión.
    Si falla, devuelve None y el mensaje de error.
    """
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",        # CAMBIAR POR TU USUARIO
            password="123456",        # CAMBIAR POR TU CONTRASEÑA
            database="sistema_productos"
        )
        return connection, None
    except Error as e:
        return None, str(e)