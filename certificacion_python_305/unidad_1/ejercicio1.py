
# Solicitar el nombre del cliente
cliente = input("Ingresa el nombre del cliente: ")

# Solicitar los precios como str
articulo1 = input("Ingresa el precio del artículo 1: ")
articulo2 = input("Ingresa el precio del artículo 2: ")
articulo3 = input("Ingresa el precio del artículo 3: ")

# Convertir de str a float
articulo1 = float(articulo1)
articulo2 = float(articulo2)
articulo3 = float(articulo3)

# Calcular el total de la compra
total = articulo1 + articulo2 + articulo3

# Mostrar los resultados
print("----- TICKET DE COMPRA -----")
print("Nombre del cliente:", cliente)
print("Total de la compra: $", total)
