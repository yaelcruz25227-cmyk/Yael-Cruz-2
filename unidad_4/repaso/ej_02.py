entradas = ("12", "doce", "0", "101", "25", " 8 ", "3.5", "1", "100")
total_piezas = 0
entradas_aceptadas = 0

for texto in entradas:
    print(f"Entrada: {texto}")
    try:
        numero = int(texto)
        print(f"Convertido: {numero}")
        total_piezas += numero
        entradas_aceptadas += 1
    except ValueError:
        print("No se pudo convertir")
    print("Fin del intento")

print(f"Entradas aceptadas: {entradas_aceptadas}")
print(f"Total de piezas: {total_piezas}")