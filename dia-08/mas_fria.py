# ejercicio 1 - dia 8
# consigna: con las temperaturas de la semana en una lista,
# mostrar la mas baja, sin usar min
# tiene que dar: 14

temperaturas = [18, 25, 14, 30, 16]

menor = temperaturas[0]
for i in temperaturas:
    if i < menor:
        menor = i
        
print("La mas baja es:", menor)   

