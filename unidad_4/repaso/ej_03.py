def repartir(total, texto):
    try:
        return total / int(texto)
    except ValueError as error:
        print(f"Escribe un entero ({error})")
    except ZeroDivisionError:
        print("Debe haber al menos una persona")
    return None

# 1. repartir(20, "5")
# Excepción: Ninguna.
# Devuelve: 4.0
print(repartir(20, "5"))

# 2. repartir(20, "0")
# Excepción: ZeroDivisionError (imprime "Debe haber al menos una persona").
# Devuelve: None
print(repartir(20, "0"))

# 3. repartir(20, "5.5")
# Excepción: ValueError, porque int() no convierte textos con decimales (imprime "Escribe un entero...").
# Devuelve: None
print(repartir(20, "5.5"))