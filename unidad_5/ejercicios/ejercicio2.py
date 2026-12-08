"""Organizador de archivos"""
import os
carpeta= "laboratorios_os"
print("Directorio de trabajo", os.getcwd)
os.makedirs(carpeta, exist_ok=True)

origen = os.path.join(carpeta,"borrador.txt")
origen = os.path.join(carpeta,"reporte.txt")
with open(origen, "w", encoding="utf-8")as archivo:
    archivo.write("Inventario de practicas")

os.replace(origen, destino)
print(sorted(os.listdir(carpeta)))