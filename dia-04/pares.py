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