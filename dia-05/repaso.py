n = int(input("Determina cantidad de numeros: "))

acumulador = 0 
for numero in range(1,n+1):
    if numero % 3 == 0:
        acumulador = acumulador + numero

print(acumulador)
