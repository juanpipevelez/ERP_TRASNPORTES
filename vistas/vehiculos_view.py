import tkinter as tk
from tkinter import messagebox
from dao.contexto import vehiculo_dao, notificar_cambios

class VehiculosView:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestión de Vehículos")

        frame = tk.Frame(root)
        frame.pack(padx=10, pady=10)

        tk.Label(frame, text="Placa").grid(row=0, column=0)
        tk.Label(frame, text="Marca").grid(row=1, column=0)
        tk.Label(frame, text="Modelo").grid(row=2, column=0)
        tk.Label(frame, text="Estado").grid(row=3, column=0)

        self.placa = tk.Entry(frame)
        self.marca = tk.Entry(frame)
        self.modelo = tk.Entry(frame)
        self.estado = tk.Entry(frame)

        self.placa.grid(row=0, column=1)
        self.marca.grid(row=1, column=1)
        self.modelo.grid(row=2, column=1)
        self.estado.grid(row=3, column=1)

        tk.Button(frame, text="Guardar", command=self.guardar).grid(row=4, column=0)
        tk.Button(frame, text="Listar", command=self.listar).grid(row=4, column=1)

        self.lista = tk.Listbox(frame, width=80)
        self.lista.grid(row=5, column=0, columnspan=2)

        self.listar()

    def guardar(self):
        vehiculo_dao.insertar(
        self.placa.get(),
        self.marca.get(),
        self.modelo.get(),
        self.estado.get()
    )

        messagebox.showinfo("OK", "Vehículo guardado")

        self.listar()

    # integración
    notificar_cambios()

    def listar(self):
        self.lista.delete(0, tk.END)
        for v in vehiculo_dao.consultar():
            self.lista.insert(tk.END, f"{v.placa} | {v.marca} | {v.modelo} | {v.estado}")
