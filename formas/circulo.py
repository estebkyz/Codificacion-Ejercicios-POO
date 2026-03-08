import math
from formaGeometrica import FormaGeometrica


class Circulo(FormaGeometrica):
    PI = math.pi

    def __init__(self, color, radio):
        super().__init__(color)
        self.__radio = radio

    def get_radio(self):
        return self.__radio

    def set_radio(self, radio):
        self.__radio = radio

    def calcular_area(self):
        return self.PI * self.__radio ** 2

    def mostrar_informacion(self):
        print(f"Círculo | Color: {self.get_color()} | Radio: {self.__radio} | "
              f"Área: {self.calcular_area()}")