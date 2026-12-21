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