import tkinter as tk
from tkinter import ttk
from vistas.empleados_view import EmpleadosView
from vistas.vehiculos_view import VehiculosView
from vistas.dashboard_view import DashboardView
from vistas.colilla_view import ColillaView


class MenuView:
    def __init__(self, root):
        self.root = root
        self.root.title("ERP Transportes Jarol Cañaveral")
        self.root.geometry("550x600")

        # 🎨 COLORES
        self.bg = "#F4F6F9"
        self.primary = "#0B2A4A"
        self.secondary = "#1F4E79"
        self.accent = "#F57C00"
        self.white = "#FFFFFF"

        root.configure(bg=self.bg)

        # 🎨 ESTILO
        style = ttk.Style()
        style.theme_use("clam")

        style.configure("Title.TLabel",
                        background=self.bg,
                        font=("Segoe UI", 20, "bold"),
                        foreground=self.primary)

        style.configure("Menu.TButton",
                        font=("Segoe UI", 12, "bold"),
                        padding=12,
                        background=self.primary,
                        foreground="white",
                        borderwidth=0)

        style.map("Menu.TButton",
                  background=[("active", self.secondary)])

        style.configure("Exit.TButton",
                        font=("Segoe UI", 12, "bold"),
                        padding=12,
                        background=self.accent,
                        foreground="white",
                        borderwidth=0)

        # 📦 CONTENEDOR PRINCIPAL
        container = tk.Frame(root, bg=self.bg)
        container.pack(expand=True)

        # 🏷️ TÍTULO
        ttk.Label(container,
                  text="ERP TRANSPORTES",
                  style="Title.TLabel").pack(pady=30)

        # 📦 FRAME DE BOTONES (SIMULA TARJETA)
        card = tk.Frame(container,
                        bg=self.white,
                        bd=0,
                        highlightthickness=1,
                        highlightbackground="#e0e0e0")
        card.pack(padx=20, pady=10, fill="both")

        # 🔘 BOTONES
        self.crear_boton(card, "👨‍💼 Empleados", self.abrir_empleados)
        self.crear_boton(card, "🚚 Vehículos", self.abrir_vehiculos)
        self.crear_boton(card, "📊 Dashboard", self.abrir_dashboard)
        self.crear_boton(card, "💰 Colilla de Pago", self.abrir_colilla)

        ttk.Button(container,
                   text="❌ Salir",
                   style="Exit.TButton",
                   width=25,
                   command=root.quit).pack(pady=20)

    # 🔧 BOTÓN BONITO
    def crear_boton(self, parent, texto, comando):
        btn = ttk.Button(parent,
                         text=texto,
                         style="Menu.TButton",
                         command=comando)
        btn.pack(pady=10, padx=20, fill="x")

    # 🔗 FUNCIONES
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