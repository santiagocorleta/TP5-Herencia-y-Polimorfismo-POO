import math
from abc import ABC, abstractmethod
class Punto:
    def __init__(self, x: float, y: float):
        """Constructor de la clase Punto"""
        self._x = x
        self._y = y

    def x(self) -> float:
        return self._x

    def x(self, nuevo_x: float):
        self._x = nuevo_x

    def y(self) -> float:
        return self._y

    def y(self, nuevo_y: float):
        self._y = nuevo_y

    def __str__(self) -> str:
        """Equivalente a toString() en Python para formatear el punto"""
        return f"({self._x}, {self._y})"


class ElementoGrafico(ABC):
    def __init__(self, color_hex: str, posicion_centro: Punto, nombre_capa: str):
        self._color_hex = color_hex
        self._posicion_centro = posicion_centro
        self._nombre_capa = nombre_capa

    def color_hex(self) -> str:
        return self._color_hex

    def color_hex(self, nuevo_color: str):
        self._color_hex = nuevo_color

    def posicion_centro(self) -> Punto:
        return self._posicion_centro

    def posicion_centro(self, nueva_posicion: Punto):
        self._posicion_centro = nueva_posicion

    def nombre_capa(self) -> str:
        return self._nombre_capa

    def nombre_capa(self, nuevo_nombre: str):
        self._nombre_capa = nuevo_nombre

    def mover_a(self, nuevo_destino: Punto):
        self._posicion_centro = nuevo_destino

    def calcular_area(self) -> float:
        pass

    def calcular_perimetro(self) -> float:
        pass

    def __str__(self) -> str:
        return f"Capa: '{self._nombre_capa}' | Color: {self._color_hex} | Centro: {self._posicion_centro}"

class Rectangulo(ElementoGrafico):
    def __init__(self, color_hex: str, posicion_centro: Punto, nombre_capa: str, lado_menor: float, lado_mayor: float):
        super().__init__(color_hex, posicion_centro, nombre_capa)
        self._lado_menor = lado_menor
        self._lado_mayor = lado_mayor


    def lado_menor(self) -> float:
        return self._lado_menor

    def lado_menor(self, valor: float):
        self._lado_menor = valor

    def lado_mayor(self) -> float:
        return self._lado_mayor

    def lado_mayor(self, valor: float):
        self._lado_mayor = valor

    def calcular_area(self) -> float:
        return self._lado_menor * self._lado_mayor

    def calcular_perimetro(self) -> float:
        return 2 * (self._lado_menor + self._lado_mayor)

    def escalar(self, factor: float):
        """
        Escala los lados por el factor recibido.
        MANEJO CONCEPTUAL: Un factor <= 0 no es válido en el mundo físico/geométrico 
        de un motor 2D, ya que colapsaría la figura a dimensión nula o la invertiría.
        """
        if factor <= 0:
            print(f"Error en '{self.nombre_capa}': El factor de escala debe ser mayor a 0.")
            return
        self._lado_menor *= factor
        self._lado_mayor *= factor

    def __str__(self) -> str:
        return f"{super().__str__()} | [Rectángulo] Lado Menor: {self._lado_menor}, Lado Mayor: {self._lado_mayor}"


class Elipse(ElementoGrafico):
    def __init__(self, color_hex: str, posicion_centro: Punto, nombre_capa: str, radio_mayor: float, radio_menor: float):
        super().__init__(color_hex, posicion_centro, nombre_capa)
        self._radio_mayor = radio_mayor  # R
        self._radio_menor = radio_menor  # r

    def radio_mayor(self) -> float:
        return self._radio_mayor

    def radio_mayor(self, valor: float):
        self._radio_mayor = valor

    def radio_menor(self) -> float:
        return self._radio_menor

    def radio_menor(self, valor: float):
        self._radio_menor = valor

    def calcular_area(self) -> float:
        return math.pi * self._radio_mayor * self._radio_menor

    def calcular_perimetro(self) -> float:
        R, r = self._radio_mayor, self._radio_menor
        return math.pi * (3 * (R + r) - math.sqrt((3 * R + r) * (R + 3 * r)))

    def escalar(self, factor: float):
        if factor <= 0:
            print(f"Error en '{self.nombre_capa}': El factor de escala debe ser mayor a 0.")
            return
        self._radio_mayor *= factor
        self._radio_menor *= factor

    def __str__(self) -> str:
        return f"{super().__str__()} | [Elipse] R: {self._radio_mayor}, r: {self._radio_menor}"


class Cuadrado(Rectangulo):
    def __init__(self, color_hex: str, posicion_centro: Punto, nombre_capa: str, lado: float):
        super().__init__(color_hex, posicion_centro, nombre_capa, lado, lado)

    def lado_menor(self) -> float:
        return self._lado_menor

    def lado_menor(self, valor: float):
        self._lado_menor = valor
        self._lado_mayor = valor 

    def lado_mayor(self) -> float:
        return self._lado_mayor

    def lado_mayor(self, valor: float):
        self._lado_menor = valor  
        self._lado_mayor = valor

    def __str__(self) -> str:
        return f"{ElementoGrafico.__str__(self)} | [Cuadrado] Lado: {self._lado_menor}"


class Circulo(Elipse):
    def __init__(self, color_hex: str, posicion_centro: Punto, nombre_capa: str, radio: float):
        super().__init__(color_hex, posicion_centro, nombre_capa, radio, radio)

    def radio_mayor(self) -> float:
        return self._radio_mayor

    def radio_mayor(self, valor: float):
        self._radio_mayor = valor
        self._radio_menor = valor 

    def radio_menor(self) -> float:
        return self._radio_menor

    def radio_menor(self, valor: float):
        self._radio_mayor = valor
        self._radio_menor = valor

    def __str__(self) -> str:
        return f"{ElementoGrafico.__str__(self)} | [Círculo] Radio: {self._radio_mayor}"

class Lienzo:
    def __init__(self):
        self._elementos = []

    def agregar_elemento(self, elemento: ElementoGrafico):
        self._elementos.append(elemento)

    def procesar_y_renderizar(self):
        """
        Recorre los elementos, aplica escala de grises, los mueve al origen
        y calcula el área total aprovechando el Polimorfismo.
        """
        area_total = 0.0

        print("\n--- INICIANDO PROCESAMIENTO DEL LIENZO ---")
        for elemento in self._elementos:
            elemento.color_hex = "#808080"           
            elemento.mover_a(Punto(0, 0))
            area_total += elemento.calcular_area()
            print(elemento)

        print("-" * 50)
        print(f"-> ÁREA TOTAL OCUPADA EN PÍXELES: {area_total:.2f} px²\n")

if __name__ == "__main__":
    mi_lienzo = Lienzo()

    rectangulo = Rectangulo("#FF0000", Punto(10, 20), "Capa Rectángulo", 5.0, 10.0)
    elipse = Elipse("#00FF00", Punto(5, 5), "Capa Elipse", 4.0, 2.0)
    cuadrado = Cuadrado("#0000FF", Punto(15, 30), "Capa Cuadrado", 4.0)
    circulo = Circulo("#FFFF00", Punto(2, 8), "Capa Círculo", 3.0)
    mi_lienzo.agregar_elemento(rectangulo)
    mi_lienzo.agregar_elemento(elipse)
    mi_lienzo.agregar_elemento(cuadrado)
    mi_lienzo.agregar_elemento(circulo)

    mi_lienzo.procesar_y_renderizar()
