from jugador import Jugador


class Equipo:
    def __init__(self, nombre, ciudad, entrenador):
        self.__nombre = nombre
        self.__ciudad = ciudad
        self.__entrenador = entrenador
        self.__jugadores = []

    def get_nombre(self):
        return self.__nombre

    def get_ciudad(self):
        return self.__ciudad

    def get_entrenador(self):
        return self.__entrenador

    def get_jugadores(self):
        return self.__jugadores

    def set_nombre(self, nombre):
        self.__nombre = nombre

    def set_ciudad(self, ciudad):
        self.__ciudad = ciudad

    def set_entrenador(self, entrenador):
        self.__entrenador = entrenador

    def agregar_jugadores(self, jugador: Jugador):
        if len(self.__jugadores) >= 24:
            print("El equipo ya tiene el máximo de 24 jugadores.")
            return
        self.__jugadores.append(jugador)
        print(f"Jugador {jugador.get_nombre()} agregado al equipo {self.__nombre}.")

    def remover_jugadores(self, jugador: Jugador):
        if jugador in self.__jugadores:
            self.__jugadores.remove(jugador)
            print(f"Jugador {jugador.get_nombre()} removido del equipo.")
        else:
            print("El jugador no pertenece a este equipo.")

    def mostrar_plantilla(self):
        print(f"\nPlantilla: {self.__nombre} ({self.__ciudad})")
        print(f"Entrenador: {self.__entrenador}")
        if not self.__jugadores:
            print("  Sin jugadores registrados.")
        for j in self.__jugadores:
            print(j)