class FormaGeometrica:
    def __init__(self, color):
        self.__color = color

    def get_color(self):
        return self.__color

    def set_color(self, color):
        self.__color = color

    def calcular_area(self):
        raise NotImplementedError("implementar calcular_area() en subclase")

    def mostrar_informacion(self):
        print(f"Forma: {self.__class__.__name__} | Color: {self.__color} | "
              f"Área: {self.calcular_area():.2f}")