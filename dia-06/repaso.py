# repaso - dia 6
# consigna: mostrar el numero mas grande de una lista, sin usar max
# tiene que dar: 20

temperaturas = [12,5,20,8]
mayor = temperaturas[0]

for nuevo in temperaturas:
    if nuevo > mayor:
        mayor = nuevo

print("El numero mayor es:", mayor)
