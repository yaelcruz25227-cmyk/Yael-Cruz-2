import io 
with io.StringIO() as registro:
    registro.write("yael\n")
    registro.write("jafet\n")
    registro.seek(0)
    contenido= registro.read()
with io.open("asistencia_io.txt","w", encoding="utf-8")as archivo:
    archivo.write(contenido)
print(contenido, end="")