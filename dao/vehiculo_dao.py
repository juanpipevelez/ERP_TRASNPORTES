from modelos.vehiculo import Vehiculo
import mysql.connector

class VehiculoDAO:
    def __init__(self):
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",        
            database="erp_transporte"
        )
        self.cursor = self.conn.cursor(dictionary=True)

    def insertar(self, placa, marca, modelo, estado):
        sql = "INSERT INTO vehiculos (placa, marca, modelo, estado) VALUES (%s, %s, %s, %s)"
        self.cursor.execute(sql, (placa, marca, modelo, estado))
        self.conn.commit()

    def consultar(self):
        self.cursor.execute("SELECT * FROM vehiculos")
        resultados = self.cursor.fetchall()
        return [Vehiculo(**r) for r in resultados]

    def listar(self):
        return self.consultar()

# Instancia global
vehiculo_dao = VehiculoDAO()
