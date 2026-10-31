colores=["Azul","Morado","Rojo","Amarillo","Negro"]
color=input("Ingresa el color")
encontrado=False
for contador in colores:
    print(contador)
    #Si el calor actual es "Rojo", detener el bucle
    if contador=="Rojo":
        print("Color encontrado! Saliendo del bucle")
        encontrado=True
        break
if not encontrado:
    print("El color, no se encontro")