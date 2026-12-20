import tkinter as tk
from tkinter import messagebox,ttk
def crear_app()->None:
    global app
    app = tk.Tk()
    app.title("Strong AI")
    return app


def correr(ap):
    ap.mainloop()

programa=crear_app()
correr(programa)