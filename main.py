import os
import shutil
from pathlib import Path

#Carpeta principal
descargas = Path(r"C:\Users\lauta\OneDrive\Escritorio\Descargas")

#Creando ruta para otras carpetas
imagenes = descargas / "Imagenes"
pdfs = descargas / "PDFs"
videos = descargas / "Videos"
documentos = descargas / "Documentos"
otros = descargas / "Otros"
carpetas = [imagenes, pdfs, videos, documentos, otros]

#Recorriendo las rutas y creando carpetas si no existen
for c in carpetas:
    if not c.exists():
        os.mkdir(c)
    else:
        continue

if descargas.exists():
    archivos = os.listdir(descargas)
    #Recorriendo todos los archivos de la ruta principal
    for archivo in archivos:
        archivo_min = archivo.lower()
        ruta = descargas / archivo
        if ruta.is_dir():
            continue

        elif archivo_min.endswith((".jfif", ".jpg", ".png", ".jpeg")):
            print(f"Moviendo el archivo({archivo}) hacia la carpeta Imagenes")
            shutil.move(ruta, imagenes)
            print("Archivo movido con exito")

        elif archivo_min.endswith(".pdf"):
            print(f"Moviendo el archivo({archivo}) hacia la carpeta PDFs")
            shutil.move(ruta, pdfs)
            print("Archivo movido con exito")

        elif archivo_min.endswith(".mp4"):
            print(f"Moviendo el archivo({archivo}) hacia la carpeta Videos")
            shutil.move(ruta, videos)
            print("Archivo movido con exito")

        elif archivo_min.endswith((".docx", ".doc", ".txt")):
            print(f"Moviendo el archivo({archivo}) hacia la carpeta Documentos")
            shutil.move(ruta, documentos)
            print("Archivo movido con exito")

        else:
            print(f"Moviendo {archivo}(archivo desconocido) hacia Otros")
            shutil.move(ruta, otros)
            print("Archivo desconocido movido con exito")
else:
    print("Carpeta descargas no existe")