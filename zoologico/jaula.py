from cuidador import Cuidador
from animal import Animal


class Jaula:
    def __init__(self, numero, capacidad, cuidador: Cuidador):
        self.__numero = numero
        self.__capacidad = capacidad
        self.__cuidador = cuidador
        self.__animales = []

    def get_numero(self):
        return self.__numero

    def get_capacidad(self):
        return self.__capacidad

    def get_cuidador(self):
        return self.__cuidador

    def get_animales(self):
        return self.__animales

    def set_numero(self, numero):
        self.__numero = numero

    def set_capacidad(self, capacidad):
        self.__capacidad = capacidad

    def set_cuidador(self, cuidador):
        self.__cuidador = cuidador

    def agregar_animal(self, animal: Animal):
        if len(self.__animales) >= self.__capacidad:
            print(f"Jaula {self.__numero} está llena (capacidad: {self.__capacidad}).")
            return
        self.__animales.append(animal)
        print(f"  {animal.get_nombre()} asignado a la jaula {self.__numero}.")

    def remover_animal(self, animal: Animal):
        if animal in self.__animales:
            self.__animales.remove(animal)
            print(f"  {animal.get_nombre()} removido de la jaula {self.__numero}.")
        else:
            print(f"  {animal.get_nombre()} no está en esta jaula.")

    def mostrar_info(self):
        print(f"\n  Jaula #{self.__numero} | Capacidad: {self.__capacidad} | {self.__cuidador}")
        if not self.__animales:
            print("    Sin animales.")
        for a in self.__animales:
            print(f"    - {a}")

    def alimentar_animales(self):
        print(f"\n  Cuidador {self.__cuidador.get_nombre()} alimenta la jaula #{self.__numero}:")
        for a in self.__animales:
            a.comer()

    def hacer_sonidos(self):
        print(f"\n  Sonidos en la jaula #{self.__numero}:")
        for a in self.__animales:
            a.hacer_sonido()