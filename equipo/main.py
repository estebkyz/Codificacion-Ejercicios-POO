from jugador import Jugador
from equipo import Equipo

print("Ejercicio 3")

j1 = Jugador("James Rodríguez", 32, "Mediocampista", 10)
j2 = Jugador("Falcao García", 37, "Delantero", 9)
j3 = Jugador("David Ospina", 35, "Portero", 1)
j4 = Jugador("Luis Díaz", 27, "Delantero", 7)
j5 = Jugador("Juan Cuadrado", 35, "Lateral derecho", 23)
j6 = Jugador("Yerry Mina", 29, "Defensa central", 13)

equipo1 = Equipo("Selección Colombia", "Bogotá", "Néstor Lorenzo")
equipo2 = Equipo("Atlético Nacional", "Medellín", "Efraín Juárez")

print("\nAgregando jugadores a Colombia:")
for j in [j1, j2, j3, j4]:
    equipo1.agregar_jugadores(j)

print("\nAgregando jugadores a Nacional:")
for j in [j5, j6, j3, j1]:
    equipo2.agregar_jugadores(j)

equipo1.mostrar_plantilla()
equipo2.mostrar_plantilla()

print("\nQuitando jugadores:")
equipo1.remover_jugadores(j2)
equipo1.mostrar_plantilla()