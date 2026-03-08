from mamifero import Mamifero
from aves import Aves
from cuidador import Cuidador
from jaula import Jaula

print("Ejercicio 8")

print("\nCuidadores del zoológico:")
cuidador1 = Cuidador("Camila Ríos", 8)
cuidador2 = Cuidador("Diego Leal", 12)
cuidador3 = Cuidador("Paola Vega", 5)
for c in [cuidador1, cuidador2, cuidador3]:
    print(f"  {c}")

print("\nAnimales registrados:")
m1 = Mamifero("Simba", 6, "León africano", "Corto liso")
m2 = Mamifero("Luna", 4, "Tigre de bengala", "Rayado")
m3 = Mamifero("Kongo", 10, "Gorila de montaña", "Negro denso")
m4 = Mamifero("Nala", 3, "Leopardo", "Manchado")
a1 = Aves("Cielo", 2, "Águila real", 200)
a2 = Aves("Pico", 5, "Tucán", 45)
a3 = Aves("Fénix", 7, "Flamingo", 95)
a4 = Aves("Zeus", 4, "Cóndor andino", 310)

todos_animales = [m1, m2, m3, m4, a1, a2, a3, a4]
for a in todos_animales:
    print(f"  {a}")

print("\nAsignando animales a jaulas:")
jaula1 = Jaula(1, 3, cuidador1)
jaula2 = Jaula(2, 3, cuidador2)
jaula3 = Jaula(3, 2, cuidador3)

jaula1.agregar_animal(m1)
jaula1.agregar_animal(m2)
jaula1.agregar_animal(m3)
jaula1.agregar_animal(m4)

jaula2.agregar_animal(a1)
jaula2.agregar_animal(a2)
jaula2.agregar_animal(a3)

jaula3.agregar_animal(m4)
jaula3.agregar_animal(a4)

print("Estado del zoologico")
for jaula in [jaula1, jaula2, jaula3]:
    jaula.mostrar_info()

print("Alimentaciòn:")
for jaula in [jaula1, jaula2, jaula3]:
    jaula.alimentar_animales()

print("Sonidos de animales:")
for jaula in [jaula1, jaula2, jaula3]:
    jaula.hacer_sonidos()

print("Comportamientos:")

print("\nMamíferos amamantando:")
for a in [m1, m2, m3, m4]:
    a.amamantan()

print("\nAves volando:")
for a in [a1, a2, a3, a4]:
    a.volar()