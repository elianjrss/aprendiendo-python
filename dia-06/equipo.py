equipo = [
    {"nombre": "Tevez", "goles": 11},
    {"nombre": "Riquelme", "goles": 8},
    {"nombre": "Palermo", "goles": 15}
]
total = 0
contador = 0

for jugador in equipo:
    print(jugador["nombre"], jugador["goles"])
    total = total + jugador["goles"]
    if jugador["goles"] >= 10:
        contador = contador + 1
print("Total:", total)
print("Jugadores con 10 o mas goles:", contador)

