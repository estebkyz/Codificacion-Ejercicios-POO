from cuenta_bancaria import CuentaBancaria
from datetime import date

print("Ejercicio 1")

cuenta1 = CuentaBancaria("001-123456", "Carlos Pérez", 500000, date(2020, 3, 15))
cuenta2 = CuentaBancaria("001-789012", "María López", 1200000, date(2019, 7, 22))
cuenta3 = CuentaBancaria("002-345678", "Andrés Gómez", 350000, date(2021, 1, 10))
cuenta4 = CuentaBancaria("002-901234", "Laura Martínez", 2800000, date(2018, 11, 5))

print("\nCuentas creadas:")
for cuenta in [cuenta1, cuenta2, cuenta3, cuenta4]:
    print(cuenta)

print("\nOperaciones de Carlos Pérez:")
cuenta1.depositar_dinero(200000)
cuenta1.retirar_dinero(100000)
cuenta1.retirar_dinero(900000)

print("\nOperaciones de María López:")
cuenta2.depositar_dinero(500000)
cuenta2.retirar_dinero(300000)

print("\nEstados:")
for cuenta in [cuenta1, cuenta2, cuenta3, cuenta4]:
    print(cuenta)