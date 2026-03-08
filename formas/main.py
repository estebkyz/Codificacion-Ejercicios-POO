from circulo import Circulo
from rectangulo import Rectangulo

print("Ejercicio 4")

c1 = Circulo("Rojo", 5)
c2 = Circulo("Azul", 10)
r1 = Rectangulo("Verde", 8, 4)
r2 = Rectangulo("Amarillo", 12, 6)

formas = [c1, c2, r1, r2]

print("\nInformación de formas:")
for forma in formas:
    forma.mostrar_informacion()

print("\nÁrea total de todas las formas:")
total = sum(f.calcular_area() for f in formas)
print(f"Área total: {total}")