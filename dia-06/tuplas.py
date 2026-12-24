# ejercicio 3 - dia 6
# consigna: guardar un partido en una tupla (local, visitante y goles),
# mostrar el resultado y quien gano, o empate si hicieron los mismos goles
# tiene que dar: con 2 y 1 gana boca, con 0 y 1 gana river, con 1 y 1 empate

partido =("Boca", "River", 2, 1)
local = partido[0]
visitante = partido[1]
goles_local = partido[2]
goles_visitante = partido[3]

print(local, goles_local, "-", visitante, goles_visitante)

if goles_local > goles_visitante:
    print("Gano:", local )
elif goles_visitante > goles_local:
    print("Gano:", visitante)
else:
    print("Empate")
