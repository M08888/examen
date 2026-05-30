import sqlite3
from tkinter import *
from tkinter import messagebox

conexion = sqlite3.connect("colegio.db")
cursor = conexion.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS Alumno(
    codalumno INTEGER PRIMARY KEY,
    nombre TEXT,
    apellidos TEXT,
    telefono TEXT
)
""")

conexion.commit()

def guardar():
    codigo = txtCodigo.get()
    nombre = txtNombre.get()
    apellido = txtApellido.get()
    telefono = txtTelefono.get()

    cursor.execute("""
    INSERT INTO Alumno VALUES (?, ?, ?, ?)
    """, (codigo, nombre, apellido, telefono))

    conexion.commit()

    messagebox.showinfo("Guardado", "Alumno registrado")

    limpiar()

def mostrar():
    lista.delete(0, END)

    cursor.execute("SELECT * FROM Alumno")

    registros = cursor.fetchall()

    for fila in registros:
        lista.insert(END, fila)

def actualizar():
    codigo = txtCodigo.get()
    telefono = txtTelefono.get()

    cursor.execute("""
    UPDATE Alumno
    SET telefono = ?
    WHERE codalumno = ?
    """, (telefono, codigo))

    conexion.commit()

    messagebox.showinfo("Actualizado", "Teléfono actualizado")

    mostrar()

def eliminar():
    codigo = txtCodigo.get()

    cursor.execute("""
    DELETE FROM Alumno
    WHERE codalumno = ?
    """, (codigo,))

    conexion.commit()

    messagebox.showinfo("Eliminado", "Alumno eliminado")

    mostrar()

def limpiar():
    txtCodigo.delete(0, END)
    txtNombre.delete(0, END)
    txtApellido.delete(0, END)
    txtTelefono.delete(0, END)

ventana = Tk()
ventana.title("Sistema Colegio")
ventana.geometry("500x500")

Label(ventana, text="Código").pack()
txtCodigo = Entry(ventana)
txtCodigo.pack()

Label(ventana, text="Nombre").pack()
txtNombre = Entry(ventana)
txtNombre.pack()

Label(ventana, text="Apellido").pack()
txtApellido = Entry(ventana)
txtApellido.pack()

Label(ventana, text="Teléfono").pack()
txtTelefono = Entry(ventana)
txtTelefono.pack()


Button(ventana, text="Guardar", command=guardar).pack(pady=5)

Button(ventana, text="Mostrar", command=mostrar).pack(pady=5)

Button(ventana, text="Actualizar", command=actualizar).pack(pady=5)

Button(ventana, text="Eliminar", command=eliminar).pack(pady=5)

lista = Listbox(ventana, width=60)
lista.pack(pady=20)

ventana.mainloop()