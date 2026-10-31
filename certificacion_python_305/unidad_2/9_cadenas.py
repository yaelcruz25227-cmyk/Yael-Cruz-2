#Cadenas y concatenacion con (+)
cadena1='Hola'
cadena2="Mundo"
multilinea="""Esto es una cadena
de varias lineas"""
print(cadena1 + cadena2 + multilinea)
eco="ja"*3
print(eco)
tu_nombre="Jafet"
print(tu_nombre.upper())
print(tu_nombre.lower())
frase="Me gusta filosofia"
print(frase.replace("programacion","filosofia"))
edad=16
nombre="Jafet"
mensaje=f"hola,me llamo{nombre} y tengo\n{edad}años"
print(mensaje)
texto="¡Felicidades por auncontinuer en el cecytem!!!"
cantidad_caracteres=len(texto)
print(cantidad_caracteres)
oracion="Aprender programacion es divertido"
if "java" in oracion:
    print("encontrado")
else:
    print("no esta")
ncadena="lllll"
print(ncadena.isalpha())
print(ncadena.isdigit())