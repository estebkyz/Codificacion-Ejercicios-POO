class Motor:
    def __init__(self, cilindrada, tipo_combustible, potencia):
        self.__cilindrada = cilindrada
        self.__tipo_combustible = tipo_combustible
        self.__potencia = potencia

    def get_cilindrada(self):
        return self.__cilindrada

    def get_tipo_combustible(self):
        return self.__tipo_combustible

    def get_potencia(self):
        return self.__potencia

    def set_cilindrada(self, cilindrada):
        self.__cilindrada = cilindrada

    def set_tipo_combustible(self, tipo_combustible):
        self.__tipo_combustible = tipo_combustible

    def set_potencia(self, potencia):
        self.__potencia = potencia

    def __str__(self):
        return (f"Motor({self.__cilindrada}cc, {self.__tipo_combustible}, "
                f"{self.__potencia}hp)")