notas = [7,4,9,2]
notas.append(6)
print("Primera nota:", notas[0])
print("Cantidad de notas:", len(notas) )

contador = 0

for nota in notas:
    if nota >= 6:
       contador = contador + 1

print("Aprobadas:", contador)