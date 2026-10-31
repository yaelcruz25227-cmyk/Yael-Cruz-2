#Creando una tupla
coordenadas=(10,5,20,3,30.2)
nombres=("Rafa","yael","karina")
for coordenada,coordenadas in enumerate(coordenadas):
    print(f"[{indice}] coordenadas[{coordenadas}]")
coordenadas[0]=30.9
print(coordenadas[0])