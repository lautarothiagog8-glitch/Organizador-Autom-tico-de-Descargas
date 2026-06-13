# Organizador Automático de Descargas

Proyecto realizado en Python para organizar automáticamente archivos en carpetas según su tipo.

## Funciones

* Crea las carpetas necesarias automáticamente.
* Organiza imágenes.
* Organiza PDFs.
* Organiza videos.
* Organiza documentos.
* Envía archivos desconocidos a una carpeta "Otros".

## Tipos soportados

### Imágenes

* .jpg
* .jpeg
* .png
* .jfif

### Documentos

* .docx
* .txt

### Videos

* .mp4

### PDFs

* .pdf

## Uso

1. Modificar la variable `descargas` con la ruta que se desea organizar.
2. Ejecutar el archivo Python.
3. Los archivos serán movidos automáticamente a sus carpetas correspondientes.

## Tecnologías utilizadas

* Python
* pathlib
* os
* shutil
