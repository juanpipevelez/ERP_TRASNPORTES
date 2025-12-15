import tkinter as tk
from vistas.empleados_view import EmpleadosView
from vistas.vehiculos_view import VehiculosView
from vistas.dashboard_view import DashboardView
from vistas.colilla_view import ColillaView

class MenuView:
    def __init__(self, root):
        self.root = root
        self.root.title("Menú Principal - ERP Transporte")

        self.frame = tk.Frame(root)
        self.frame.pack(padx=20, pady=20)

        tk.Label(self.frame, text="ERP TRANSPORTE", font=("Arial", 16, "bold")).pack(pady=10)

        tk.Button(self.frame, text="Empleados", width=25, command=self.abrir_empleados).pack(pady=5)
        tk.Button(self.frame, text="Vehículos", width=25, command=self.abrir_vehiculos).pack(pady=5)
        tk.Button(self.frame, text="Dashboard", width=25, command=self.abrir_dashboard).pack(pady=5)
        tk.Button(self.frame, text="Colilla de Pago", width=25, command=self.abrir_colilla).pack(pady=5)
        tk.Button(self.frame, text="Salir", width=25, command=self.root.destroy).pack(pady=10)

    # ---------- MÉTODOS ----------
    def abrir_empleados(self):
        ventana = tk.Toplevel(self.root)
        EmpleadosView(ventana)

    def abrir_vehiculos(self):
        ventana = tk.Toplevel(self.root)
        VehiculosView(ventana)

    def abrir_dashboard(self):
        ventana = tk.Toplevel(self.root)
        DashboardView(ventana)

    def abrir_colilla(self):
        ventana = tk.Toplevel(self.root)
        ColillaView(ventana)
