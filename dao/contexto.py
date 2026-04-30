from dao.empleado_dao import EmpleadoDAO
from dao.vehiculo_dao import VehiculoDAO
from dao.conexion import get_connection  # 👈 ESTA LÍNEA ES LA CLAVE

# instancias
empleado_dao = EmpleadoDAO()
vehiculo_dao = VehiculoDAO()

# obs
observadores = []

def registrar_observador(vista):
    observadores.append(vista)

def notificar_cambios():
    for obs in observadores:
        if hasattr(obs, "refrescar"):
            obs.refrescar()

def validar_usuario(usuario, password):
    conexion = get_connection()
    cursor = conexion.cursor()

    sql = "SELECT * FROM usuarios WHERE usuario=%s AND password=%s"
    cursor.execute(sql, (usuario, password))

    resultado = cursor.fetchone()

    cursor.close()
    conexion.close()

    return resultado is not None