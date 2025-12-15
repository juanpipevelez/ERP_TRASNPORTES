import tkinter as tk
from dao.contexto import empleado_dao

class ColillaView:
    def __init__(self, root):
        self.root = root
        self.root.title("Colilla de Pago")
        frame = tk.Frame(root)
        frame.pack(padx=10, pady=10)

        tk.Label(frame, text="Seleccione Empleado").grid(row=0, column=0, sticky="w")
        self.lista = tk.Listbox(frame, width=50)
        self.lista.grid(row=1, column=0, columnspan=2, pady=5)
        tk.Button(frame, text="Generar Colilla", command=self.generar_colilla).grid(row=2, column=0, pady=5)

        self.text_colilla = tk.Text(frame, width=60, height=15)
        self.text_colilla.grid(row=3, column=0, columnspan=2, pady=10)
        self.cargar_empleados()

    def cargar_empleados(self):
        self.lista.delete(0, tk.END)
        for e in empleado_dao.consultar():
            self.lista.insert(tk.END, f"{e.documento} | {e.nombre} | {e.cargo}")

    def generar_colilla(self):
        if not self.lista.curselection():
            return

        index = self.lista.curselection()[0]
        empleado = empleado_dao.consultar()[index]

        # ✅ Convertimos salario a float para evitar errores con decimal.Decimal
        salario = float(empleado.salario)
        salud = salario * 0.04
        pension = salario * 0.04
        deducciones = salud + pension
        neto = salario - deducciones

        self.text_colilla.delete("1.0", tk.END)
        self.text_colilla.insert(tk.END,
f"""
COLILLA DE PAGO
------------------------
Documento: {empleado.documento}
Nombre: {empleado.nombre}
Cargo: {empleado.cargo}

Salario base: ${salario:,.2f}
Salud (4%): -${salud:,.2f}
Pensión (4%): -${pension:,.2f}

Total deducciones: -${deducciones:,.2f}
NETO A PAGAR: ${neto:,.2f}
""")
