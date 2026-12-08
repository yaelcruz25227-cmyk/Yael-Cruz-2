def validar_edad(edad):
    if edad < 0 or edad > 120:
        raise ValueError("Edad fuera de rango")

    return edad