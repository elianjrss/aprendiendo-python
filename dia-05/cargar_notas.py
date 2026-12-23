# ejercicio 2 - dia 5
# consigna: preguntar cuantas notas se cargan, guardarlas en una lista y
# mostrar el promedio, la lista y la cantidad. si son 0, avisar
# tiene que dar: con 8, 5 y 8: promedio 7.0. con 0: no cargaste notas

notas = int(input("Cuantas notas vas a cargar? " ))
lista = []

for i in range(1, notas+1):
    nota = int(input("Nota: "))
    lista.append(nota)
  
suma = 0
for i in lista:
    suma = suma + i

if notas > 0:
    promedio = suma / notas
    print("Promedio:", promedio)
    print("Lista de notas:",lista )
    print("Cantidad de notas:", notas)
else:
    print("No cargaste notas")



