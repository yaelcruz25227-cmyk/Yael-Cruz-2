promedio=[7,8,6,9,10]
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
    
    