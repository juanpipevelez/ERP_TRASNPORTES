import tkinter as tk
from tkinter import ttk
from dao.contexto import empleado_dao, registrar_observador
from datetime import datetime
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
from config_empresa import EMPRESA


class ColillaView:
    def __init__(self, root):
        self.root = root
        self.root.title("Colilla de Pago")

        # nuevoestilo
        style = ttk.Style()
        style.theme_use("clam")

        style.configure("Primary.TButton",
                        background="#0B2A4A",
                        foreground="white",
                        padding=6)

        style.map("Primary.TButton",
                  background=[("active", "#1F4E79")])

        style.configure("Accent.TButton",
                        background="#F57C00",
                        foreground="white")

        frame = tk.Frame(root)
        frame.pack(padx=10, pady=10)

        tk.Label(frame, text="Seleccione Empleado").grid(row=0, column=0, sticky="w")

        self.lista = tk.Listbox(frame, width=50)
        self.lista.grid(row=1, column=0, columnspan=2, pady=5)

        # ✅ BOTONES CON ESTILO
        ttk.Button(frame, text="Generar Colilla",
                   style="Primary.TButton",
                   command=self.generar_colilla)\
            .grid(row=2, column=0, pady=5)

        ttk.Button(frame, text="Exportar PDF",
                   style="Accent.TButton",
                   command=self.exportar_pdf)\
            .grid(row=2, column=1)

        self.text_colilla = tk.Text(frame, width=60, height=15)
        self.text_colilla.grid(row=3, column=0, columnspan=2, pady=10)

        registrar_observador(self)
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

        salario = float(empleado.salario)
        salud = salario * 0.04
        pension = salario * 0.04
        deducciones = salud + pension
        neto = salario - deducciones

        self.text_colilla.delete("1.0", tk.END)

        fecha = datetime.now().strftime("%d/%m/%Y")

        self.text_colilla.insert(tk.END, f"""
========================================
   ERP TRANSPORTES JAROL CAÑAVERAL
   NIT: 71709229-0
========================================

Fecha: {fecha}

----------------------------------------
        COLILLA DE PAGO
----------------------------------------

Documento: {empleado.documento}
Nombre: {empleado.nombre}
Cargo: {empleado.cargo}

----------------------------------------
        DEVENGADO
----------------------------------------
Salario base:        ${salario:,.2f}

----------------------------------------
        DEDUCCIONES
----------------------------------------
Salud (4%):         -${salud:,.2f}
Pensión (4%):       -${pension:,.2f}

----------------------------------------
Total deducciones:  -${deducciones:,.2f}

========================================
NETO A PAGAR:       ${neto:,.2f}
========================================

Firma Empleado: ______________________
""")

    def refrescar(self):
        self.cargar_empleados()

    def exportar_pdf(self):
        if not self.lista.curselection():
            return

        index = self.lista.curselection()[0]
        empleado = empleado_dao.consultar()[index]

        salario = float(empleado.salario)
        salud = salario * 0.04
        pension = salario * 0.04
        deducciones = salud + pension
        neto = salario - deducciones

        doc = SimpleDocTemplate(f"colilla_{empleado.documento}.pdf")
        styles = getSampleStyleSheet()

        contenido = []

        #Logo nuevo
        logo = Image("logo1.png", width=140, height=70)
        logo.hAlign = 'CENTER'
        contenido.append(logo)
        contenido.append(Spacer(1, 10))

        # ENCABEZADO
        contenido.append(Paragraph(f"<b>{EMPRESA['nombre']}</b>", styles['Title']))
        contenido.append(Paragraph(f"<para align='center'>NIT: {EMPRESA['nit']}</para>",styles['Normal']))
        contenido.append(Paragraph(f"<para align='center'>{EMPRESA['direccion']}</para>",styles['Normal']))
        contenido.append(Paragraph(f"<para align='center'>Tel: {EMPRESA['telefono']}</para>",styles['Normal']))
        contenido.append(Spacer(1, 15))

        contenido.append(Paragraph("<para align='center'><b>COLILLA DE PAGO</b></para>",styles['Heading2']))
        contenido.append(Spacer(1, 20))

        # DATOS
        contenido.append(Paragraph(f"<para align='center'><b>Documento:</b> {empleado.documento}</para>",styles['Normal']))
        contenido.append(Paragraph(f"<para align='center'><b>Nombre:</b> {empleado.nombre}</para>",styles['Normal']))
        contenido.append(Paragraph(f"<para align='center'><b>Cargo:</b> {empleado.cargo}</para>",styles['Normal']))
        contenido.append(Spacer(1, 20))

        # TABLA
        tabla = Table([
            ["Concepto", "Valor"],
            ["Salario base", f"${salario:,.2f}"],
            ["Salud (4%)", f"-${salud:,.2f}"],
            ["Pensión (4%)", f"-${pension:,.2f}"],
            ["Total deducciones", f"-${deducciones:,.2f}"],
            ["NETO A PAGAR", f"${neto:,.2f}"],
        ], colWidths=[250, 180])

        tabla.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#0B2A4A")),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),

            ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),

            ('BACKGROUND', (0, -1), (-1, -1), colors.HexColor("#F57C00")),
            ('TEXTCOLOR', (0, -1), (-1, -1), colors.white),
            ('FONTNAME', (0, -1), (-1, -1), 'Helvetica-Bold'),

            ('ALIGN', (1, 1), (-1, -1), 'RIGHT'),

            ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
            ('TOPPADDING', (0, 0), (-1, -1), 8),
        ]))

        contenido.append(tabla)
        contenido.append(Spacer(1, 20))

        # FIRMA
        contenido.append(Paragraph("Firma Empleado: ____________________", styles['Normal']))

        doc.build(contenido)

        from tkinter import messagebox
        messagebox.showinfo("PDF", "Colilla PDF generada")