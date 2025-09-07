import tkinter as tk
from tkinter import messagebox
from datetime import datetime
from pathlib import Path
import os

# Colores personalizados
COLOR_FONDO = "#4B0C25"
COLOR_TEXTO = "#FFFFFF"
COLOR_BOTON = "#800040"
COLOR_BOTON_HOVER = "#A00060"

# Validaciones
def es_entero(valor):
    try:
        int(valor)
        return True
    except ValueError:
        return False

def es_telefono_valido(valor):
    return valor.isdigit() and len(valor) >= 7

# Acciones
def limpiar_campos():
    tbNombre.delete(0, tk.END)
    tbApellidos.delete(0, tk.END)
    tbEdad.delete(0, tk.END)
    tbEstatura.delete(0, tk.END)
    tbTelefono.delete(0, tk.END)
    var_genero.set(0)

def guardar_valores():
    nombres = tbNombre.get()
    apellidos = tbApellidos.get()
    edad = tbEdad.get()
    estatura = tbEstatura.get()
    telefono = tbTelefono.get()
    genero = "Hombre" if var_genero.get() == 1 else "Mujer" if var_genero.get() == 2 else "No especificado"

    if not es_entero(edad):
        messagebox.showerror("Error", "La edad debe ser un numero entero.")
        return

    if not es_telefono_valido(telefono):
        messagebox.showerror("Error", "El telefono debe contener solo numeros y tener al menos 7 digitos.")
        return

    fecha_hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    datos = (
        f"Fecha: {fecha_hora}\n"
        f"Nombres: {nombres}\n"
        f"Apellidos: {apellidos}\n"
        f"Edad: {edad} anos\n"
        f"Estatura: {estatura}\n"
        f"Telefonos: {telefono}\n"
        f"Genero: {genero}"
    )

    ruta_descargas = Path.home() / "Downloads" / "IAPyForm_registros.txt"
    with open(ruta_descargas, "a") as archivo:
        archivo.write(datos + "\n\n")

    messagebox.showinfo("Informacion", "Datos guardados con exito:\n\n" + datos)
    limpiar_campos()

def crear_boton(texto, comando, x, y):
    boton = tk.Button(ventana, text=texto, bg=COLOR_BOTON, fg=COLOR_TEXTO, command=comando)
    boton.place(x=x, y=y, width=120)
    boton.bind("<Enter>", lambda e: boton.config(bg=COLOR_BOTON_HOVER))
    boton.bind("<Leave>", lambda e: boton.config(bg=COLOR_BOTON))
    return boton

# Ventana principal
ventana = tk.Tk()
ventana.geometry("500x580")
ventana.title("Formulario Vr.01")
ventana.configure(bg=COLOR_FONDO)
ventana.resizable(False, False)

# Logo textual
logo = tk.Label(ventana, text="IAPyForm", font=("Arial", 24, "bold"), bg=COLOR_FONDO, fg=COLOR_TEXTO)
logo.place(x=170, y=20)

# Variables
var_genero = tk.IntVar()

# Campos
campos = [
    ("Nombres", 80), ("Apellidos", 130), ("Telefono", 180),
    ("Edad", 230), ("Estatura", 280)
]
entradas = {}

for texto, y in campos:
    label = tk.Label(ventana, text=texto + ":", bg=COLOR_FONDO, fg=COLOR_TEXTO)
    label.place(x=30, y=y)
    entry = tk.Entry(ventana)
    entry.place(x=150, y=y, width=300)
    entradas[texto] = entry

tbNombre = entradas["Nombres"]
tbApellidos = entradas["Apellidos"]
tbTelefono = entradas["Telefono"]
tbEdad = entradas["Edad"]
tbEstatura = entradas["Estatura"]

# Genero
lbGenero = tk.Label(ventana, text="Genero:", bg=COLOR_FONDO, fg=COLOR_TEXTO)
lbGenero.place(x=30, y=330)

rbHombre = tk.Radiobutton(ventana, text="Hombre", variable=var_genero, value=1,
                          bg=COLOR_FONDO, fg=COLOR_TEXTO, selectcolor=COLOR_FONDO,
                          font=("Arial", 10))
rbHombre.place(x=150, y=330)

rbMujer = tk.Radiobutton(ventana, text="Mujer", variable=var_genero, value=2,
                         bg=COLOR_FONDO, fg=COLOR_TEXTO, selectcolor=COLOR_FONDO,
                         font=("Arial", 10))
rbMujer.place(x=250, y=330)

# Botones
crear_boton("Guardar", guardar_valores, 100, 400)
crear_boton("Borrar valores", limpiar_campos, 260, 400)

# Ejecutar
ventana.mainloop()
