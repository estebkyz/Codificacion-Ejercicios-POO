from empleado import Empleado


class Contratista(Empleado):
    def __init__(self, id, nombre, salario, tarifa_hora, horas_trabajadas):
        super().__init__(id, nombre, salario)
        self.__tarifa_hora = tarifa_hora
        self.__horas_trabajadas = horas_trabajadas

    def get_tarifa_hora(self):
        return self.__tarifa_hora

    def get_horas_trabajadas(self):
        return self.__horas_trabajadas

    def set_tarifa_hora(self, tarifa_hora):
        self.__tarifa_hora = tarifa_hora

    def set_horas_trabajadas(self, horas_trabajadas):
        self.__horas_trabajadas = horas_trabajadas

    def calcular_salario(self):
        return self.__tarifa_hora * self.__horas_trabajadas

    def __str__(self):
        return (f"[CONTRATISTA] [{self.get_id()}] {self.get_nombre()} | "
                f"Tarifa: ${self.__tarifa_hora}/h | "
                f"Horas: {self.__horas_trabajadas} | "
                f"Total: ${self.calcular_salario()}")