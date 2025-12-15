from modelos.empleado import Empleado
import mysql.connector

class EmpleadoDAO:
    def __init__(self):
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",       
            database="erp_transporte"
        )
        self.cursor = self.conn.cursor(dictionary=True)

    def insertar(self, documento, nombre, cargo, salario):
        sql = "INSERT INTO empleados (documento, nombre, cargo, salario) VALUES (%s, %s, %s, %s)"
        self.cursor.execute(sql, (documento, nombre, cargo, salario))
        self.conn.commit()

    def consultar(self):
        self.cursor.execute("SELECT * FROM empleados")
        resultados = self.cursor.fetchall()
        return [Empleado(**r) for r in resultados]

    def listar(self):
        return self.consultar()

# Instancia global
empleado_dao = EmpleadoDAO()
