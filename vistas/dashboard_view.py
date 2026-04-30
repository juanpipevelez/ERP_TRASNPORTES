import tkinter as tk
from dao.contexto import empleado_dao, vehiculo_dao, registrar_observador

class DashboardView:
    def __init__(self, root):
        self.root = root
        self.root.title("Dashboard - ERP Transporte")

        frame = tk.Frame(root)
        frame.pack(padx=10, pady=10)

        tk.Label(frame, text="Empleados", font=("Arial", 12, "bold")).grid(row=0, column=0)
        tk.Label(frame, text="Vehículos", font=("Arial", 12, "bold")).grid(row=0, column=1)

        self.text_empleados = tk.Text(frame, width=40, height=15)
        self.text_vehiculos = tk.Text(frame, width=40, height=15)

        self.text_empleados.grid(row=1, column=0, padx=10)
        self.text_vehiculos.grid(row=1, column=1, padx=10)

        tk.Button(root, text="Actualizar Dashboard", command=self.cargar_datos).pack(pady=5)
        registrar_observador(self)
        self.cargar_datos()

    def cargar_datos(self):
        self.text_empleados.delete("1.0", tk.END)
        self.text_vehiculos.delete("1.0", tk.END)

        for e in empleado_dao.consultar():
            self.text_empleados.insert(tk.END, f"{e.documento} | {e.nombre} | {e.cargo} | ${e.salario:,.2f}\n")

        for v in vehiculo_dao.consultar():
            self.text_vehiculos.insert(tk.END, f"{v.placa} | {v.marca} | {v.modelo} | {v.estado}\n")
