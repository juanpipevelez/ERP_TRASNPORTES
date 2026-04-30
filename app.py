import tkinter as tk
from vistas.login_view import LoginView


# loggin
def main():
    root = tk.Tk()
    LoginView(root)
    root.mainloop()


if __name__ == "__main__":
    main()
