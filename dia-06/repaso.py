temperaturas = [12,5,20,8]
mayor = temperaturas[0]

for nuevo in temperaturas:
    if nuevo > mayor:
        mayor = nuevo

print("El numero mayor es:", mayor)
