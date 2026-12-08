def convertir(texto):
    try:
        return int(texto)
    finally:
        print("Fin de la conversión")

entradas = ("12", "doce", "0", "101", "25", " 8 ", "3.5", "1", "100")
total_piezas = 0
entradas_aceptadas = 0

for texto in entradas:
    try:
        cantidad = convertir(texto)
        total_piezas += cantidad
        entradas_aceptadas += 1
    except ValueError:
        print(f"Entrada inválida: {texto}")

print(f"Entradas aceptadas: {entradas_aceptadas}")
print(f"Total de piezas: {total_piezas}")