# ejercicio 1 - dia 4
# consigna: pedir una nota y, si no esta entre 0 y 10, volver a pedirla.
# mostrar si promociono (7 o mas), aprobo (4 a 6) o desaprobo
# tiene que dar: 8 promociono, 5 aprobo, 2 desaprobo

nota = int(input("nota: "))
while nota < 0 or nota > 10:
    print("nota invalida")
    nota = int(input("nota: "))
if nota >= 7:
    print("promociono")
elif nota >= 4:
    print("aprobo")
else:
    print("desaprobo")