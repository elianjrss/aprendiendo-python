# ejercicio 1 - dia 6
# consigna: crear un diccionario de un jugador con 10 goles, sumarle un gol,
# agregarle la posicion y mostrar sus datos y cuantos tiene
# tiene que dar: goles 11, datos 4

jugador = {"nombre": "Tevez", "equipo": "Boca Juniors", "goles": 10}
print("Nombre:", jugador["nombre"])

jugador["goles"] = jugador["goles"] + 1
print("Goles:", jugador["goles"])
jugador["posicion"] = "Delantero"
print("Posicion:", jugador["posicion"])
print("Datos:", len(jugador))

