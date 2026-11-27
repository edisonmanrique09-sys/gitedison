import tkinter as tk
from tkinter import messagebox, ttk

ventana = tk.Tk()
ventana.title("Saludo interactivo")
ventana.geometry("360x180")


def saludar():
    nombre = entrada.get().strip()
    if not nombre:
        messagebox.showwarning("Dato requerido", "Ingrese su nombre")
        return
    messagebox.showinfo("Saludo", f"¡Hola, {nombre}!")


ttk.Label(ventana, text="Nombre:").pack(pady=(16, 4))

entrada = ttk.Entry(ventana)
entrada.pack(padx=20, fill="x")

ttk.Button(ventana, text="Saludar", command=saludar).pack(pady=12)

ventana.mainloop()