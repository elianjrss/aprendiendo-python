# ejercicio 1 - dia 5
# consigna: con una lista de notas, agregar un 6 al final y mostrar
# la primera nota, cuantas hay y cuantas son 6 o mas
# tiene que dar: primera 7, cantidad 5, aprobadas 3

notas = [7,4,9,2]
notas.append(6)
print("Primera nota:", notas[0])
print("Cantidad de notas:", len(notas) )

contador = 0

for nota in notas:
    if nota >= 6:
       contador = contador + 1

print("Aprobadas:", contador)