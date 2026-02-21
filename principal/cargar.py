from tkinter import filedialog,messagebox
import tkinter as tk



def seleccionar_video(nombre,label):
    """
    Abre el diálogo para seleccionar un video y coloca su ruta en el Entry.
    """
    file_path = filedialog.askopenfilename(
        title="Selecciona un archivo de video",
        initialdir="/",
        filetypes=[
            ("Archivos de Video", "*.mp4 *.avi *.mov *.mkv *.flv *.webm"),
            ("Todos los archivos", "*.*")
        ]
    )

    if file_path:
        # Borra el contenido actual del Entry y luego inserta la nueva ruta
        nombre.delete(0, tk.END)
        nombre.insert(0, file_path)
        label.config(text="Video seleccionado. Listo para extraer audio.")
    else:
        nombre.delete(0, tk.END)
        label.config(text="Ningún video seleccionado.")
        messagebox.showinfo("Proceso Cancelado", "No se seleccionó ningún video.")