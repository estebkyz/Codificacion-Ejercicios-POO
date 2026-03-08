from motor import Motor
from automovil import Automovil

print("Ejercicio 2")

motor1 = Motor(2000, "Gasolina", 150)
motor2 = Motor(1600, "Diesel", 120)
motor3 = Motor(3000, "Gasolina", 250)
motor4 = Motor(1000, "Híbrido", 90)

auto1 = Automovil("Toyota", "Corolla", 2022, "Blanco", motor1)
auto2 = Automovil("Chevrolet", "Spark", 2021, "Rojo", motor2)
auto3 = Automovil("BMW", "Serie 3", 2023, "Negro", motor3)
auto4 = Automovil("Renault", "Logan", 2020, "Gris", motor4)

print("\nAutomóviles registrados")
for auto in [auto1, auto2, auto3, auto4]:
    print(auto)

print("\nDetalle del motor (Auto 4)")

m = auto4.get_motor()
print(f"  Cilindrada: {m.get_cilindrada()}cc")
print(f"  Combustible: {m.get_tipo_combustible()}")
print(f"  Potencia: {m.get_potencia()}hp")