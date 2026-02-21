from tkinter import filedialog

def seleccionar_video():
        filedialog.askopenfilename(
        title="Selecciona un archivo de video",
        initialdir="/",
        filetypes=[
            ("Archivos de Video", "*.mp4 *.avi *.mov *.mkv *.flv *.webm"),
            ("Todos los archivos", "*.*")
        ]
    )