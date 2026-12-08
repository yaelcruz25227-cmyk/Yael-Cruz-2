def suma(a, b):return a + b
def resta(a, b):return a - b
def division(a, b):return a / b
def multiplicacion(a, b):return a*b

try:
    n1=float(input("primer numero:"))
    n2=float(input("segundo numero:"))
    div=division(n1,n2)
except ValueError:
    print("Error:Solo numeros")
except ZeroDivisionError:
    print("Error:No se puede dividir entre 0.")
    print(f"Suma:{n1,n2}")