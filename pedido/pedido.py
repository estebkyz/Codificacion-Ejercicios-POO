from cliente import Cliente
from producto import Producto


class Pedido:
    def __init__(self, cliente, fecha):
        self.__cliente = cliente
        self.__fecha = fecha
        self.__items = []
        self.__total = 0

    def get_cliente(self):
        return self.__cliente

    def get_fecha(self):
        return self.__fecha

    def get_items(self):
        return self.__items

    def get_total(self):
        return self.__total

    def set_cliente(self, cliente):
        self.__cliente = cliente

    def set_fecha(self, fecha):
        self.__fecha = fecha

    def agregar_item(self, producto: Producto, cantidad=1):
        self.__items.append((producto, cantidad))
        self.__total += producto.get_precio() * cantidad
        print(f"  + {producto.get_nombre()} x{cantidad} agregado.")

    def mostrar_pedido(self):
        print(f"Pedido de: {self.__cliente.get_nombre()}")
        print(f"Fecha: {self.__fecha}")
        print("Items:")
        for prod, cant in self.__items:
            subtotal = prod.get_precio() * cant
            print(f"  {prod.get_nombre()} x{cant} = ${subtotal}")
        print(f"Total: ${self.__total}")
        print(f"{'-'*50}")