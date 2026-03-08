from motor import Motor


class Automovil:
    def __init__(self, marca, modelo, anio, color, motor):
        self.__marca = marca
        self.__modelo = modelo
        self.__anio = anio
        self.__color = color
        self.__motor = motor

    def get_marca(self):
        return self.__marca

    def get_modelo(self):
        return self.__modelo

    def get_anio(self):
        return self.__anio

    def get_color(self):
        return self.__color

    def get_motor(self):
        return self.__motor

    def set_marca(self, marca):
        self.__marca = marca

    def set_modelo(self, modelo):
        self.__modelo = modelo

    def set_anio(self, anio):
        self.__anio = anio

    def set_color(self, color):
        self.__color = color

    def set_motor(self, motor):
        self.__motor = motor

    def __str__(self):
        return (f"{self.__anio} {self.__marca} {self.__modelo} | Color: {self.__color} | "
                f"{self.__motor}")