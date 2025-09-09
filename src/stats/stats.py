import math
from collections import Counter

class Stats:
    def promedio(self, numeros):
        """Calcula la media aritmética de una lista de números."""
        if not numeros:
            return 0
        return sum(numeros) / len(numeros)

    def mediana(self, numeros):
        """Encuentra el valor mediano de una lista de números."""
        n = len(numeros)
        if n == 0:
            return 0
        numeros_ordenados = sorted(numeros)
        mitad = n // 2
        if n % 2 == 0:
            return (numeros_ordenados[mitad - 1] + numeros_ordenados[mitad]) / 2
        else:
            return numeros_ordenados[mitad]

    def moda(self, numeros):
        """Encuentra el valor que aparece con mayor frecuencia en la lista."""
        if not numeros:
            return None
        conteo = Counter(numeros)
        max_frec = max(conteo.values())
        for num in numeros:
            if conteo[num] == max_frec:
                return num

    def desviacion_estandar(self, numeros):
        """Calcula la desviación estándar poblacional."""
        n = len(numeros)
        if n == 0:
            return 0
        media = self.promedio(numeros)
        suma_cuadrados = sum((x - media)**2 for x in numeros)
        return math.sqrt(suma_cuadrados / n)

    def varianza(self, numeros):
        """Calcula la varianza (cuadrado de la desviación estándar)."""
        n = len(numeros)
        if n == 0:
            return 0
        media = self.promedio(numeros)
        return sum((x - media)**2 for x in numeros) / n

    def rango(self, numeros):
        """Calcula el rango (máximo - mínimo)."""
        if not numeros:
            return 0
        return max(numeros) - min(numeros)
