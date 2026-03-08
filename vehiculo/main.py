from terrestres import Terrestres
from barcos import Barcos

print("Ejercicio 6")

t1 = Terrestres("Toyota", "Hilux", 5, 4)
t2 = Terrestres("Mercedes", "Actros", 2, 18)
b1 = Barcos("Carnival", "Vista", 3000, "Turbina")
b2 = Barcos("Yamaha", "242X", 8, "Motor fuera de borda")

vehiculos = [t1, t2, b1, b2]

print("\nVehículos registrados:")
for v in vehiculos:
    print(v)

print("\nMover()")
for v in vehiculos:
    v.mover()

print("\nMétodos:")
t1.frenar()
t2.frenar()
b1.anclar()
b2.anclar()