import os

def crear_carpeta(nombre_carpeta="GATO EXTRACTOR"):
    """Crea una carpeta en el escritorio del usuario y devuelve su ruta."""
    desktop_path = os.path.join(os.path.expanduser("~"), "Desktop")
    ruta_carpeta = os.path.join(desktop_path, nombre_carpeta)
    os.makedirs(ruta_carpeta, exist_ok=True)
    return ruta_carpeta








    



