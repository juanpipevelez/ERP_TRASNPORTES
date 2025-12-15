import tkinter as tk
from tkinter import messagebox
from vistas.menu_view import MenuView

# --- LOGIN ---
def login():
    def iniciar_sesion():
        usuario = entry_usuario.get()
        clave = entry_clave.get()
        if usuario == "admin" and clave == "1234":
            messagebox.showinfo("Login", "Acceso permitido ✅")
            login_root.destroy()
            abrir_menu()
        else:
            messagebox.showerror("Login", "Usuario o contraseña incorrectos ❌")

    login_root = tk.Tk()
    login_root.title("Login - ERP Transporte")

    tk.Label(login_root, text="Usuario").grid(row=0, column=0, padx=10, pady=5)
    tk.Label(login_root, text="Contraseña").grid(row=1, column=0, padx=10, pady=5)

    entry_usuario = tk.Entry(login_root)
    entry_clave = tk.Entry(login_root, show="*")

    entry_usuario.grid(row=0, column=1, padx=10, pady=5)
    entry_clave.grid(row=1, column=1, padx=10, pady=5)

    tk.Button(login_root, text="Ingresar", command=iniciar_sesion).grid(row=2, column=0, columnspan=2, pady=10)

    login_root.mainloop()

# --- ABRIR MENÚ PRINCIPAL ---
def abrir_menu():
    root = tk.Tk()
    app = MenuView(root)
    root.mainloop()

# --- INICIO ---
if __name__ == "__main__":
    login()
