# repaso - dia 5
# consigna: pedir un numero n y mostrar la suma de los
# multiplos de 3 que hay entre 1 y n, incluido n
# tiene que dar: con 10: 18, con 9: 18, con 2: 0

n = int(input("Determina cantidad de numeros: "))

acumulador = 0 
for numero in range(1,n+1):
    if numero % 3 == 0:
        acumulador = acumulador + numero

print(acumulador)
