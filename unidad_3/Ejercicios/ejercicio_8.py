"""Eliminar un borrador y avisar si el archivo no existe"""
import os #Permite eliminar unarchivo con os.remove()
try:
    #Buscar el archivo en la carpeta de trabajo e intentar eliminarlo
    os.remove("grupo_nuevo.txt")
except FileExistsError:
    #Si python no encuentra el archivo, muestra este aviso
    print("El archivo ya no existe")              