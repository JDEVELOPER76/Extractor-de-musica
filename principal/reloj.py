from datetime import datetime

def actualizar_hora(etiqueta):
    ahora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    etiqueta.config(text=ahora)
    etiqueta.after(1000, lambda:actualizar_hora(etiqueta))  # Actualiza cada 1000 ms (1 segundo)


