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



