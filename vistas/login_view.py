import tkinter as tk
from tkinter import ttk, messagebox
from dao.contexto import validar_usuario
from vistas.menu_view import MenuView


class LoginView:
    def __init__(self, root):
        self.root = root
        self.root.title("Login ERP")
        self.root.geometry("350x300")
        self.root.configure(bg="#F4F6F9")

        style = ttk.Style()
        style.theme_use("clam")

        style.configure("Login.TButton",
                        background="#0B2A4A",
                        foreground="white",
                        padding=6)

        frame = tk.Frame(root, bg="#F4F6F9")
        frame.pack(expand=True)

        tk.Label(frame, text="INICIAR SESIÓN",
                 font=("Segoe UI", 14, "bold"),
                 bg="#F4F6F9",
                 fg="#0B2A4A").pack(pady=20)

        tk.Label(frame, text="Usuario", bg="#F4F6F9").pack()
        self.usuario = tk.Entry(frame)
        self.usuario.pack(pady=5)

        tk.Label(frame, text="Contraseña", bg="#F4F6F9").pack()
        self.password = tk.Entry(frame, show="*")
        self.password.pack(pady=5)

        ttk.Button(frame, text="Ingresar",
                   style="Login.TButton",
                   command=self.login).pack(pady=15)

    def login(self):
        user = self.usuario.get()
        pwd = self.password.get()

        if validar_usuario(user, pwd):
            self.root.destroy()

            nueva = tk.Tk()
            MenuView(nueva)
            nueva.mainloop()
        else:
            messagebox.showerror("Error", "Usuario o contraseña incorrectos")