from cliente import Cliente
from producto import Producto
from pedido import Pedido
from datetime import date

print("Ejercicio 7")

cli1 = Cliente("Esteban Torres", "esteban@email.com", "3001234567")
cli2 = Cliente("Valentina Cruz", "vale@email.com", "3109876543")
cli3 = Cliente("Miguel Herrera", "miguel@email.com", "3205555555")
cli4 = Cliente("Daniela Mora", "dani@email.com", "3154441122")

p1 = Producto("P001", "Laptop", 2500000)
p2 = Producto("P002", "Mouse inalámbrico", 85000)
p3 = Producto("P003", "Monitor 24\"", 650000)
p4 = Producto("P004", "Teclado mecánico", 180000)

print("\nCrea pedidos")
pedido1 = Pedido(cli1, date.today())
pedido1.agregar_item(p1)
pedido1.agregar_item(p2, 2)

pedido2 = Pedido(cli2, date.today())
pedido2.agregar_item(p3)
pedido2.agregar_item(p4)

pedido3 = Pedido(cli3, date.today())
pedido3.agregar_item(p1)
pedido3.agregar_item(p3)
pedido3.agregar_item(p2)

pedido4 = Pedido(cli4, date.today())
pedido4.agregar_item(p4, 3)

for pedido in [pedido1, pedido2, pedido3, pedido4]:
    pedido.mostrar_pedido()