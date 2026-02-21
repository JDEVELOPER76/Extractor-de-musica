from moviepy import VideoFileClip
import os
import threading
from tkinter import messagebox
from hacer_carpeta.nueva_carpeta import crear_carpeta


nueva_carpeta = crear_carpeta(nombre_carpeta="GATO EXTRACTOR")

def extract_audio_from_video(entrada):
    def trabajo():
        try:
            if not entrada.get():
                messagebox.showerror("Error", "Por favor ingresa la ruta del video")
                return
            
            ruta_video = entrada.get()
            
            if not os.path.exists(ruta_video):
                messagebox.showerror("Error", "El archivo de video no existe")
                return
            
            video = VideoFileClip(ruta_video)
            if video.audio is None:
                messagebox.showerror("Error", "El video no contiene audio")
                video.close()
                return
            
            nombre_video = os.path.splitext(os.path.basename(ruta_video))[0]
            ruta_audio_salida = os.path.join(nueva_carpeta, f"{nombre_video}_audio.mp3")
            
            os.makedirs(nueva_carpeta, exist_ok=True)
            
            video.audio.write_audiofile(ruta_audio_salida)
            
            video.close()
            
            messagebox.showinfo("Éxito", f"Audio extraído correctamente en:\n{ruta_audio_salida}")
        
        except Exception as e:
            messagebox.showerror("Error", f"Ocurrió un error: {str(e)}")
    
    threading.Thread(target=trabajo, daemon=True).start()


