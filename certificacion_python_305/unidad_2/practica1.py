alumnos=[]
cantidad=int(input("¿Cuantos alumnos quieres agregar"))
for contador in range(cantidad):
    nombres=input(f"Ingresa los nombre,{contador+1}")
    alumnos.append(nombres)
print("\nTu lista de alumnos:")
print(alumnos)


promedio=[]
promedio=int(input("¿Cuantos promedios quieres agregar"))
for contador in range(cantidad):
    calificaciones=input(f"Ingresa las calificaciones,{contador+1}")
    promedios.append(calificaciones)
print("\nTu lista de promedio:")
print(promedio)

promedio=[1,2,3,4,5,6,7,8,9,10]
#1.Encontrar el promedio mas bajo, encontrar el promedio mas alto en ciclo for
#Suponemos inicialmente que el promedio mas bajo es el primer elemento
promedio_bajo=promedio[0]
for contador in promedio:
    if contador<promedio_bajo:
        promedio_bajo=contador
print(promedio_bajo)
promedio_alto=promedio[0]
for contador in promedio:
    if contador>promedio_alto:
        promedio_alto=contador
print(promedio_alto) 