import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",  # ← si tienes contraseña la pones aquí
        database="erp_transporte"
    )