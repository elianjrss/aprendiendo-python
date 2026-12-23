# ejercicio 3 - dia 4
# consigna: pedir un numero n y contar cuantos pares
# y cuantos impares hay entre 1 y n
# tiene que dar: con 7: pares 3, impares 4

n = int(input("Escribi cantidad de numeros: "))

pares = 0
impares = 0

for numero in range(1, n+1):
    if numero % 2 == 0:
        pares += 1
    else: 
        impares += 1

print("pares:", pares)
print("impares:", impares)