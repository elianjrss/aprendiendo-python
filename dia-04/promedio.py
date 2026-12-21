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
