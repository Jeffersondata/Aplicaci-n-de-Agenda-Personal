#principales librerias necesarias para el proyecto (contenedores)
import tkinter as tk # sirve para crear ventanas, botones, campos de texto
from tkinter import ttk # sirve para mejorar el diseño de los componentes
from tkinter import messagebox #sirve para interactuar mensajes emergentes con la app y usuario

class Miagenda:
    def __init__(self, root):
        self.root = root
        self.root.title("Mi Agenda Personal") #titulo de la app

        # la raiz de la interfaz Gráfica del cuadro de texto
        self.main_frame = ttk.Frame(root, padding="10")
        self.main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # TreeView para mostrar eventos
        self.tree = ttk.Treeview(self.main_frame, columns=("Fecha", "Hora", "Descripción"), show="headings")
        self.tree.heading("Fecha", text="Fecha")
        self.tree.heading("Hora", text="Hora")
        self.tree.heading("Descripción", text="Descripción",)
        self.tree.grid(row=0, column=0, columnspan=3, pady=10, sticky=(tk.W, tk.E))

        # Campos de entrada, donde cada entrada tiene su medida
        ttk.Label(self.main_frame, text="Fecha:").grid(row=1, column=0, sticky=tk.W, pady=2)
        self.fecha_entry = ttk.Entry(self.main_frame, width=20,)
        self.fecha_entry.grid(row=1, column=1, columnspan=2, sticky=(tk.W, tk.E), pady=4)

        ttk.Label(self.main_frame, text="Hora:").grid(row=2, column=0, sticky=tk.W, pady=2)
        self.hora_entry = ttk.Entry(self.main_frame, width=20,)
        self.hora_entry.grid(row=2, column=1, columnspan=2, sticky=(tk.W, tk.E), pady=2)

        ttk.Label(self.main_frame, text="Descripción:").grid(row=3, column=0, sticky=tk.W, pady=2)
        self.descripcion_entry = ttk.Entry(self.main_frame, width=40,)
        self.descripcion_entry.grid(row=3, column=1, columnspan=2, sticky=(tk.W, tk.E), pady=2)

        # estos son los codigos para crear los botones
        self.agregar_btn = ttk.Button(self.main_frame, text="Agregar Evento", command=self.agregar_evento)
        self.agregar_btn.grid(row=4, column=0, pady=10)

        self.eliminar_btn = ttk.Button(self.main_frame, text="Borrar Evento Seleccionado", command=self.eliminar_evento)
        self.eliminar_btn.grid(row=4, column=1, pady=10)

        self.salir_btn = ttk.Button(self.main_frame, text="Salir", command=self.salir_app)
        self.salir_btn.grid(row=4, column=2, pady=10)

        # Aquí se programarán los botones y se manejarán los eventos.

        # Organización con Contenedores (Inicialización)
        # Se usarán Frames para organizar mejor la interfaz si es necesario.

    def agregar_evento(self):
        fecha = self.fecha_entry.get()
        hora = self.hora_entry.get()
        descripcion = self.descripcion_entry.get()

        if fecha and hora and descripcion:
            self.tree.insert("", tk.END, values=(fecha, hora, descripcion))
            # Limpiar campos de entrada
            self.fecha_entry.delete(0, tk.END)
            self.hora_entry.delete(0, tk.END)
            self.descripcion_entry.delete(0, tk.END)
            #comandos messagebox que permite enviar y dar click dentro de la app al usuario
        else:
            messagebox.showwarning("Advertencia", "Primero completa todos los campos.")

    def eliminar_evento(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Advertencia", "Primero  selecciona un evento para eliminar.")
            return

        # Implementación opcional de diálogo de confirmación
        confirm = messagebox.askyesno("Confirmar Eliminación", "¿Está seguro de que desea eliminar el evento seleccionado?")
        if confirm:
            self.tree.delete(selected_item)

    def salir_app(self):
        if messagebox.askokcancel("Salir", "¿Adios vuelve pronto?"):
            self.root.destroy()
#codigo listo para ejecutar el bloque
if __name__ == "__main__":
    root = tk.Tk() # crea la venta abierta
    app = Miagenda(root) # variable de la class donde trasporta a la venta principal
    root.mainloop() #mantiene la ventaja abierta