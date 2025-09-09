import math

class Geometria:
    # Rectángulo
    def perimetro_rectangulo(self, base, altura):
        return 2 * (base + altura)

    def area_rectangulo(self, base, altura):
        return base * altura

    # Círculo
    def perimetro_circulo(self, radio):
        return 2 * math.pi * radio

    def area_circulo(self, radio):
        return math.pi * radio**2

    # Triángulo
    def perimetro_triangulo(self, lado1, lado2, lado3):
        return lado1 + lado2 + lado3

    def area_triangulo(self, base, altura):
        return (base * altura) / 2

    def es_triangulo_valido(self, a, b, c):
        return a + b > c and a + c > b and b + c > a

    # Trapecio
    def area_trapecio(self, base_mayor, base_menor, altura):
        return ((base_mayor + base_menor) * altura) / 2

    # Rombo
    def area_rombo(self, diagonal_mayor, diagonal_menor):
        return (diagonal_mayor * diagonal_menor) / 2

    # Polígonos regulares
    def perimetro_pentagono_regular(self, lado):
        return 5 * lado

    def area_pentagono_regular(self, lado):
        return (5 * lado**2) / (4 * math.tan(math.pi/5))

    def perimetro_hexagono_regular(self, lado):
        return 6 * lado

    def area_hexagono_regular(self, lado):
        return (3 * math.sqrt(3) * lado**2) / 2

    # Volúmenes
    def volumen_cubo(self, lado):
        return lado**3

    def area_superficie_cubo(self, lado):
        return 6 * lado**2

    def volumen_esfera(self, radio):
        return (4/3) * math.pi * radio**3

    def area_superficie_esfera(self, radio):
        return 4 * math.pi * radio**2

    def volumen_cilindro(self, radio, altura):
        return math.pi * radio**2 * altura

    def area_superficie_cilindro(self, radio, altura):
        return 2 * math.pi * radio * (radio + altura)

    # Distancias y puntos
    def distancia_entre_puntos(self, x1, y1, x2, y2):
        return math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

    def punto_medio(self, x1, y1, x2, y2):
        return ((x1 + x2)/2, (y1 + y2)/2)

    # Rectas
    def pendiente_recta(self, x1, y1, x2, y2):
        if x2 - x1 == 0:
            return None  # Pendiente infinita
        return (y2 - y1) / (x2 - x1)

    def ecuacion_recta(self, x1, y1, x2, y2):
        m = self.pendiente_recta(x1, y1, x2, y2)
        if m is None:
            return f"x = {x1}"
        b = y1 - m * x1
        return f"y = {m}x + {b}"

    # Polígonos regulares genéricos
    def perimetro_poligono_regular(self, lado, n_lados):
        return n_lados * lado

    def area_poligono_regular(self, lado, n_lados):
        return (n_lados * lado**2) / (4 * math.tan(math.pi / n_lados))
