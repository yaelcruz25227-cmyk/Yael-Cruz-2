def convertir(texto):
    try:
        return int(texto)
    except ValueError:
        print("Error: debes escribir un numero")
        return None

print(convertir("8"))