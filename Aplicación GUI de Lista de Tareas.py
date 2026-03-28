import tkinter as tk
from tkinter import messagebox


# --- Funciones (Lógica de la Aplicación y Manejo de Eventos) ---

def agregar_tarea(event=None):
    """
    Añade la tarea escrita en el Entry al Listbox.
    El parámetro 'event=None' permite que la función sea llamada tanto
    por el botón (sin evento) como por la tecla Enter (que envía un evento).
    """
    tarea = entrada_tarea.get()  # Obtener el texto ingresado
    if tarea.strip() != "":  # Validar que no sean solo espacios en blanco
        lista_tareas.insert(tk.END, tarea)  # Insertar al final de la lista
        entrada_tarea.delete(0, tk.END)  # Limpiar el campo de entrada
    else:
        messagebox.showwarning("Advertencia", "Por favor, escribe una tarea.")


def marcar_completada(event=None):
    """
    Cambia el estilo visual de la tarea seleccionada para indicar que está terminada.
    También acepta 'event=None' para funcionar con el doble clic.
    """
    try:
        # Obtener el índice de la tarea seleccionada
        indice_seleccionado = lista_tareas.curselection()[0]

        # Cambiar el color de fondo y texto del elemento seleccionado
        lista_tareas.itemconfig(indice_seleccionado, {'bg': '#d3f8d3', 'fg': '#808080'})
        # Deseleccionar para que se vea claramente el cambio de color
        lista_tareas.selection_clear(0, tk.END)
    except IndexError:
        messagebox.showwarning("Advertencia", "Por favor, selecciona una tarea primero.")


def eliminar_tarea():
    """
    Elimina la tarea seleccionada del Listbox.
    """
    try:
        indice_seleccionado = lista_tareas.curselection()[0]
        lista_tareas.delete(indice_seleccionado)
    except IndexError:
        messagebox.showwarning("Advertencia", "Por favor, selecciona una tarea para eliminarla.")


# --- Configuración de la Interfaz Gráfica (GUI) ---

# Crear la ventana principal
ventana = tk.Tk()
ventana.title("Gestor de Lista de Tareas")
ventana.geometry("400x500")
ventana.config(padx=20, pady=20)  # Márgenes internos

# 1. Campo de entrada (Entry)
marco_entrada = tk.Frame(ventana)
marco_entrada.pack(pady=10)

entrada_tarea = tk.Entry(marco_entrada, width=30, font=("Helvetica", 12))
entrada_tarea.pack(side=tk.LEFT, padx=5)

# Evento: Añadir tarea presionando la tecla "Enter"
entrada_tarea.bind("<Return>", agregar_tarea)

boton_anadir = tk.Button(marco_entrada, text="Añadir Tarea", command=agregar_tarea, bg="#4CAF50", fg="white")
boton_anadir.pack(side=tk.LEFT)

# 2. Componente de lista (Listbox) para mostrar las tareas
marco_lista = tk.Frame(ventana)
marco_lista.pack(pady=10, fill=tk.BOTH, expand=True)

# Añadir una barra de desplazamiento (Scrollbar) para listas largas
scrollbar = tk.Scrollbar(marco_lista)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

lista_tareas = tk.Listbox(marco_lista, width=40, height=15, font=("Helvetica", 12), selectbackground="#a6a6a6")
lista_tareas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

# Conectar el Listbox con el Scrollbar
lista_tareas.config(yscrollcommand=scrollbar.set)
scrollbar.config(command=lista_tareas.yview)

# Evento Opcional: Marcar como completada al hacer doble clic en la tarea
lista_tareas.bind("<Double-Button-1>", marcar_completada)

# 3. Botones de acción (Completar y Eliminar)
marco_botones = tk.Frame(ventana)
marco_botones.pack(pady=10)

boton_completar = tk.Button(marco_botones, text="Marcar como Completada", command=marcar_completada, bg="#2196F3",
                            fg="white")
boton_completar.pack(side=tk.LEFT, padx=5)

boton_eliminar = tk.Button(marco_botones, text="Eliminar Tarea", command=eliminar_tarea, bg="#f44336", fg="white")
boton_eliminar.pack(side=tk.LEFT, padx=5)

# --- Bucle principal ---
# Iniciar la aplicación y esperar interacciones del usuario
ventana.mainloop()