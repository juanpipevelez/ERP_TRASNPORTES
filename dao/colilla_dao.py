import mysql.connector
from modelos.colilla import Colilla


class ColillaDAO:
    def __init__(self):
        self.host = "localhost"
        self.user = "root"
        self.password = ""
        self.database = "empresa_db"

    def conectar(self):
        return mysql.connector.connect(
            host=self.host,
            user=self.user,
            password=self.password,
            database=self.database
        )

    def insertar(self, colilla: Colilla):
        conexion = self.conectar()
        cursor = conexion.cursor()
        cursor.execute(
            "INSERT INTO colillas (empleado_id, fecha_pago, salario_base, deducciones, total_pagar) VALUES (%s,%s,%s,%s,%s)",
            (colilla.empleado_id, colilla.fecha_pago, colilla.salario_base, colilla.deducciones, colilla.total_pagar)
        )
        conexion.commit()
        cursor.close()
        conexion.close()
