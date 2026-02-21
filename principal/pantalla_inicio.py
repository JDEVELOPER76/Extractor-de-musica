import tkinter as tk
from PIL import Image , ImageTk
from principal.cargar import seleccionar_video
from audio_get.dx import extract_audio_from_video 
from principal.reloj import actualizar_hora
import os

# Obtener la ruta base del proyecto
base_dir = os.path.dirname(os.path.dirname(__file__))
ICON = os.path.join(base_dir, "imagenes", "gato_frame.ico")
IMG = os.path.join(base_dir, "imagenes", "gato_frame.png")
imagen = Image.open(IMG)

    
ventana = tk.Tk()
ventana.title("GATO EXTRACTOR")
ventana.state("zoomed")
ventana.minsize(900,600)
ventana.iconbitmap(ICON)
frame = tk.Frame(ventana, bd=2,bg="lightblue" ,relief="groove")
frame.place(relx=0.0, rely=0.0, relwidth=0.3, relheight=1.0)
label_dentro_frame = tk.Label(frame, text="GATO EXTRACTOR",bg="lightblue",font=("times",20))
label_dentro_frame.pack(pady=20)
##imagen y frame
max_width = int(ventana.winfo_screenwidth() * 0.7) 
max_height = int(ventana.winfo_screenheight() * 0.7)
imagen.thumbnail((max_width, max_height), Image.LANCZOS)
img_tk = ImageTk.PhotoImage(imagen)
label_imagen = tk.Label(frame, image=img_tk,bg="lightblue")
label_imagen.pack(pady=20)
label_imagen.image = img_tk
###funciones del otro lado del frame
titulo_extractor = tk.Label(ventana,text="SUBE TU VIDEO PARA EXTRAER EL AUDIO",font=("time",19))
titulo_extractor.place(x=625,y=20)
nombre_video =tk.Entry(width=70, font=("Arial", 10), bd=2, relief="groove")
nombre_video.place(x=650,y=100)
cargar_video = tk.Button(ventana,text="SUBIR VIDEO",font=("time",18),bg="lightgreen",width=13,height=1,bd=5,command=lambda:seleccionar_video(nombre=nombre_video,label=label_nombre))
cargar_video.place(x=830,y=170)
label_nombre = tk.Label(ventana,text="Esperando la seleccion del video para extraccion",font=("times",25))
label_nombre.place(x=630 , y=350)
extraer = tk.Button(ventana , text ="Convertir",font=("times",17),width=9,height=1,bg="lightblue",command=lambda:extract_audio_from_video(nombre_video))
extraer.place(x=870,y=450)
####### time
fecha = tk.Label(frame,font=("Helvetica", 20),bg="lightblue")
fecha.place(x=100,y=650)
actualizar_hora(etiqueta=fecha)




   