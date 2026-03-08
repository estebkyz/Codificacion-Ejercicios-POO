from empleadoFijo import EmpleadoFijo
from contratista import Contratista

print("Ejercicio 5")

ef1 = EmpleadoFijo("E001", "Sofia Torres", 3500000, 3500000)
ef2 = EmpleadoFijo("E002", "Jorge Vargas", 5200000, 5200000)
ct1 = Contratista("C001", "Daniela Ríos", 0, 50000, 160)
ct2 = Contratista("C002", "Andrés Mejía", 0, 75000, 120)

empleados = [ef1, ef2, ct1, ct2]

print("\nLista de empleados:")
for e in empleados:
    print(f"  {e}")

print("\nNómina total")
total = sum(e.calcular_salario() for e in empleados)
for e in empleados:
    print(f"  {e.get_nombre()}: ${e.calcular_salario()}")
print(f" {'-'*40}")
print(f"Total nòmina: ${total}")

print("\nActualizar horas de Daniela:")
ct1.set_horas_trabajadas(200)
print(f"  {ct1}")