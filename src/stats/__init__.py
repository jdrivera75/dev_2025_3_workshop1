class Stats:
    def promedio(self, numeros):
        return sum(numeros) / len(numeros) if numeros else 0
    
    def mediana(self, numeros):
        nums = sorted(numeros)
        n = len(nums)
        mitad = n // 2
        if n % 2 == 0:
            return (nums[mitad - 1] + nums[mitad]) / 2
        else:
            return nums[mitad]
    
    def moda(self, numeros):
        frecuencia = {}
        for num in numeros:
            frecuencia[num] = frecuencia.get(num, 0) + 1
        max_frec = max(frecuencia.values())
        for num in numeros:
            if frecuencia[num] == max_frec:
                return num
    
    def desviacion_estandar(self, numeros):
        prom = self.promedio(numeros)
        var = sum((x - prom) ** 2 for x in numeros) / len(numeros)
        return var ** 0.5
    
    def varianza(self, numeros):
        prom = self.promedio(numeros)
        return sum((x - prom) ** 2 for x in numeros) / len(numeros)
    
    def rango(self, numeros):
        return max(numeros) - min(numeros) if numeros else 0
