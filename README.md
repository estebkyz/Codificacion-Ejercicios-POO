# Ejercicios de Programación Orientada a Objetos — Python

Repositorio con 8 ejercicios de POO en Python, organizados en carpetas. Cada ejercicio separa sus clases en archivos independientes que se comunican mediante `import`.

---

## Estructura general

```
📁 automovil/
📁 cuenta_bancaria/
📁 empleado/
📁 equipo/
📁 formas/
📁 pedido/
📁 vehiculo/
📁 zoologico/
```

En cada carpeta hay un `main.py` que ejecuta el ejercicio. El resto de archivos contienen las clases.

---

## Ejercicio 1 — Cuenta Bancaria

**Carpeta:** `cuenta_bancaria/`  
**Concepto:** Encapsulamiento

| Archivo | Descripción |
|---|---|
| `cuenta_bancaria.py` | Clase `CuentaBancaria` con atributos privados: número de cuenta, titular, saldo y fecha de apertura. Métodos para depositar y retirar dinero con validaciones. |
| `main.py` | Crea 4 cuentas, realiza depósitos y retiros, e imprime el estado final de cada cuenta. |

---

## Ejercicio 2 — Automóvil y Motor

**Carpeta:** `automovil/`  
**Concepto:** Composición (un `Automovil` contiene un `Motor`)

| Archivo | Descripción |
|---|---|
| `motor.py` | Clase `Motor` con cilindrada, tipo de combustible y potencia. |
| `automovil.py` | Clase `Automovil` con marca, modelo, año, color y un objeto `Motor`. |
| `main.py` | Crea 4 motores y 4 autos, los asocia e imprime la información de cada uno. |

---

## Ejercicio 3 — Equipo y Jugador

**Carpeta:** `equipo/`  
**Concepto:** Agregación (un `Equipo` gestiona una lista de `Jugador`)

| Archivo | Descripción |
|---|---|
| `jugador.py` | Clase `Jugador` con nombre, edad, posición y número de camiseta. |
| `equipo.py` | Clase `Equipo` con nombre, ciudad y entrenador. Permite agregar y remover jugadores con un límite de 24. Muestra la plantilla completa. |
| `main.py` | Crea 2 equipos, asigna jugadores, muestra las plantillas y remueve un jugador. |

---

## Ejercicio 4 — Formas Geométricas

**Carpeta:** `formas/`  
**Concepto:** Herencia y polimorfismo

| Archivo | Descripción |
|---|---|
| `forma_geometrica.py` | Clase base abstracta con atributo `color` y método abstracto `calcular_area()`. |
| `circulo.py` | Hereda de `FormaGeometrica`. Calcula el área usando `π * radio²`. |
| `rectangulo.py` | Hereda de `FormaGeometrica`. Calcula el área como `base * altura`. |
| `main.py` | Crea 2 círculos y 2 rectángulos, muestra su información y calcula el área total. |

---

## Ejercicio 5 — Empleados

**Carpeta:** `empleado/`  
**Concepto:** Herencia con método abstracto `calcular_salario()`

| Archivo | Descripción |
|---|---|
| `empleado.py` | Clase base con `id`, `nombre` y `salario`. Define `calcular_salario()` como método abstracto. |
| `empleado_fijo.py` | Hereda de `Empleado`. Su salario es un monto fijo mensual. |
| `contratista.py` | Hereda de `Empleado`. Su salario se calcula como `tarifa_hora × horas_trabajadas`. |
| `main.py` | Crea empleados de ambos tipos, imprime la nómina total y actualiza las horas de un contratista. |

---

## Ejercicio 6 — Vehículos

**Carpeta:** `vehiculo/`  
**Concepto:** Herencia con comportamientos específicos por subclase

| Archivo | Descripción |
|---|---|
| `vehiculo.py` | Clase base con `marca`, `modelo` y `capacidad_pasajeros`. Tiene el método `mover()`. |
| `terrestres.py` | Hereda de `Vehiculo`. Agrega `numero_ruedas` y el método `frenar()`. |
| `barcos.py` | Hereda de `Vehiculo`. Agrega `tipo_propulsion` y el método `anclar()`. |
| `main.py` | Crea 2 vehículos terrestres y 2 barcos, los mueve y llama a sus métodos específicos. |

---

## Ejercicio 7 — Sistema de Pedidos

**Carpeta:** `pedido/`  
**Concepto:** Composición múltiple (`Pedido` contiene `Cliente` y `Producto`)

| Archivo | Descripción |
|---|---|
| `cliente.py` | Clase `Cliente` con nombre, email y teléfono. |
| `producto.py` | Clase `Producto` con código, nombre y precio. |
| `pedido.py` | Clase `Pedido` que asocia un cliente con una lista de productos y cantidades. Calcula el total automáticamente. |
| `main.py` | Crea 4 clientes, 4 productos y 4 pedidos con diferentes combinaciones. Imprime el detalle de cada pedido. |

---

## Ejercicio 8 — Zoológico

**Carpeta:** `zoologico/`  
**Concepto:** Herencia + composición + polimorfismo aplicados juntos

| Archivo | Descripción |
|---|---|
| `animal.py` | Clase base abstracta con `nombre`, `edad` y `especie`. Define `hacer_sonido()` como método abstracto y `comer()` como método concreto. |
| `mamifero.py` | Hereda de `Animal`. Agrega `tipo_pelaje` y los métodos `amamantan()` y `hacer_sonido()`. |
| `aves.py` | Hereda de `Animal`. Agrega `envergadura_alas` y los métodos `volar()` y `hacer_sonido()`. |
| `cuidador.py` | Clase independiente con `nombre` y `anios_experiencia`. |
| `jaula.py` | Contiene una lista de animales y un cuidador. Controla la capacidad máxima. Permite alimentar a los animales y hacer que emitan sonidos. |
| `main.py` | Crea 3 cuidadores, 4 mamíferos, 4 aves y 3 jaulas. Asigna animales, muestra el estado del zoológico y demuestra polimorfismo llamando a `hacer_sonido()` y `comer()` en todos los animales. |

---

## Conceptos de POO aplicados

| Concepto | Ejercicios |
|---|---|
| Encapsulamiento (atributos `__privados`) | Todos |
| Composición | 2, 7, 8 |
| Agregación | 3, 8 |
| Herencia | 4, 5, 6, 8 |
| Polimorfismo | 4, 5, 6, 8 |
| Métodos abstractos | 4, 5, 8 |

---

## Cómo ejecutar

Entrar a la carpeta del ejercicio y correr el archivo principal:

```bash
cd cuenta_bancaria
python main.py
```

> Requiere Python 3.8 o superior. No necesita librerías externas.

## Video Zoologico: https://www.youtube.com/watch?v=MpMJZwBzYYo

