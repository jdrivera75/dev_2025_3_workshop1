import math

class Magic:
    """
    Clase con métodos para juegos matemáticos, secuencias especiales y algoritmos numéricos.
    Incluye Fibonacci, números primos, números perfectos, triángulo de Pascal, factorial, MCD, MCM, suma de dígitos,
    números Armstrong y verificación de cuadrados mágicos.
    """

    # ---------------- Fibonacci ----------------
    def fibonacci(self, n):
        if n == 0: return 0
        if n == 1: return 1
        a, b = 0, 1
        for _ in range(2, n+1):
            a, b = b, a + b
        return b

    def secuencia_fibonacci(self, n):
        return [self.fibonacci(i) for i in range(n)]

    # ---------------- Números primos ----------------
    def es_primo(self, n):
        if n < 2: return False
        for i in range(2, int(n**0.5)+1):
            if n % i == 0:
                return False
        return True

    def generar_primos(self, n):
        return [i for i in range(2, n+1) if self.es_primo(i)]

    # ---------------- Números perfectos ----------------
    def es_numero_perfecto(self, n):
        return sum(i for i in range(1, n) if n % i == 0) == n

    # ---------------- Triángulo de Pascal ----------------
    def triangulo_pascal(self, filas):
        resultado = []
        for i in range(filas):
            fila = [1]*(i+1)
            for j in range(1, i):
                fila[j] = resultado[i-1][j-1] + resultado[i-1][j]
            resultado.append(fila)
        return resultado

    # ---------------- Factorial ----------------
    def factorial(self, n):
        resultado = 1
        for i in range(1, n+1):
            resultado *= i
        return resultado

    # ---------------- MCD y MCM ----------------
    def mcd(self, a, b):
        while b:
            a, b = b, a % b
        return a

    def mcm(self, a, b):
        return abs(a*b)//self.mcd(a,b)

    # ---------------- Suma de dígitos ----------------
    def suma_digitos(self, n):
        return sum(int(d) for d in str(abs(n)))

    # ---------------- Número de Armstrong ----------------
    def es_numero_armstrong(self, n):
        digitos = str(abs(n))
        p = len(digitos)
        return sum(int(d)**p for d in digitos) == n

    # ---------------- Cuadrado mágico ----------------
    def es_cuadrado_magico(self, matriz):
        n = len(matriz)
        if n == 0 or any(len(fila) != n for fila in matriz):
            return False

        # Suma de referencia
        suma_ref = sum(matriz[0])

        # Filas y columnas
        for i in range(n):
            if sum(matriz[i]) != suma_ref:
                return False
            if sum(matriz[j][i] for j in range(n)) != suma_ref:
                return False

        # Diagonales
        if sum(matriz[i][i] for i in range(n)) != suma_ref:
            return False
        if sum(matriz[i][n-1-i] for i in range(n)) != suma_ref:
            return False

        return True
