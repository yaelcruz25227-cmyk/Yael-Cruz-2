#Creando un diccionario en python
persona={
    "nombre":"Yael",
    "edad":16
    "profesion":"ingenieria",
    "estudiante":False
}
print(persona)
#Accediendoa un valor en especifico
print(persona["estudiante"])
#Se puede usar el metodo .get()
#Es util porque no da error si la clave no existe
print(persona.get("edad"))
#Modificar un valor existente
persona["edad"]=16
print(persona.get("edad"))
#Agregar un par(clave:valor)
persona["ciudad"]="San pepe ranch"
print(persona)
#RECORRER DICCIONARIO CON UN BLUCLE
for clave,valor in persona.items():
    print(f"{clave}:{valor}")