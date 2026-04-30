import tkinter as tk
from tkinter import messagebox
from dao.contexto import empleado_dao, notificar_cambios

class EmpleadosView:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestión de Empleados")

        frame = tk.Frame(root)
        frame.pack(padx=10, pady=10)

        # Formulario
        tk.Label(frame, text="Documento").grid(row=0, column=0)
        tk.Label(frame, text="Nombre").grid(row=1, column=0)
        tk.Label(frame, text="Cargo").grid(row=2, column=0)
        tk.Label(frame, text="Salario").grid(row=3, column=0)

        self.doc = tk.Entry(frame)
        self.nom = tk.Entry(frame)
        self.car = tk.Entry(frame)
        self.sal = tk.Entry(frame)

        self.doc.grid(row=0, column=1)
        self.nom.grid(row=1, column=1)
        self.car.grid(row=2, column=1)
        self.sal.grid(row=3, column=1)

        # Botones
        tk.Button(frame, text="Guardar", command=self.guardar).grid(row=4, column=0)
        tk.Button(frame, text="Listar", command=self.listar).grid(row=4, column=1)

        # Lista
        self.lista = tk.Listbox(frame, width=80)
        self.lista.grid(row=5, column=0, columnspan=2)

        self.listar()

    # Metodos
    def guardar(self):
        empleado_dao.insertar(
            self.doc.get(),
            self.nom.get(),
            self.car.get(),
            float(self.sal.get())
        )

        messagebox.showinfo("OK", "Empleado guardado")

        self.listar()

        # integración
        notificar_cambios()

    def listar(self):
        self.lista.delete(0, tk.END)

        for e in empleado_dao.consultar():
            self.lista.insert(
                tk.END,
                f"{e.documento} | {e.nombre} | {e.cargo} | ${float(e.salario):,.2f}"
            )