try:
     #Ejemplo 1 si manejo de excepciones
    numero1=int(input("Ingresa el primer numero"))
    numero2=int(input("Ingresa el segundo numero"))
    resultado=numero1/numero2
    print(resultado)
except ZeroDivisionError:
    print("DIVISION ENTRE CERO FALLIDA")
except ValueError:
    print("SOLO INTRODUCE NUMEROS")
else:
    print("el resultado", resultado)
finally:
    print("programa finalizado")