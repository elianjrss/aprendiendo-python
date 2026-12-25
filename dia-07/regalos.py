# ejercicio 1 - dia 7
# consigna: con una lista de regalos (para quien y precio),
# mostrar cada uno y el total gastado
# tiene que dar: total 20000

regalos = [
    {"para": "mama", "precio": 8000},
    {"para": "papa", "precio": 5000},
    {"para": "abuela", "precio": 7000}
]
total = 0
for i in regalos:
    print(i["para"], i["precio"])
    total += i["precio"] 

print("Total:", total)