from animal import Animal


class Aves(Animal):
    def __init__(self, nombre, edad, especie, longitud_alas):
        super().__init__(nombre, edad, especie)
        self.__longitud_alas = longitud_alas

    def get_longitud_alas(self):
        return self.__longitud_alas

    def set_longitud_alas(self, env):
        self.__longitud_alas = env

    def volar(self):
        print(f"{self.get_nombre()} vuela con una longitud de alas de {self.__longitud_alas}cm.")

    def hacer_sonido(self):
        print(f"{self.get_nombre()} canta o pía.")

    def __str__(self):
        return super().__str__() + f" | longitud de alas: {self.__longitud_alas}cm"