# ejercicio 2 - dia 4
# consigna: pedir numeros hasta que se ingrese 0 y mostrar
# cuantos se cargaron, la suma y el promedio
# tiene que dar: con 4, 6, 5 y 0: cantidad 3, suma 15, promedio 5.0

cantidad = 0
suma = 0

numero = int(input("numero (0 para terminar): "))

while numero != 0:
    cantidad += 1
    suma += numero
    numero = int(input("numero (0 para terminar): "))

if cantidad > 0:
    print("cargaste", cantidad, "numeros")
    print("suma:", suma)
    print("promedio:", suma/cantidad)
else: 
    print("no cargaste ningun numero")
