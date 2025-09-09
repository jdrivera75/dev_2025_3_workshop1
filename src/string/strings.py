class Strings:
    """
    Clase con métodos para manipulación y operaciones con cadenas de texto.
    """

    def es_palindromo(self, texto):
        texto = texto.replace(" ", "").lower()
        return texto == texto[::-1]

    def invertir_cadena(self, texto):
        resultado = ""
        for c in texto:
            resultado = c + resultado
        return resultado

    def contar_vocales(self, texto):
        return sum(1 for c in texto.lower() if c in "aeiou")

    def contar_consonantes(self, texto):
        return sum(1 for c in texto.lower() if c.isalpha() and c not in "aeiou")

    def es_anagrama(self, texto1, texto2):
        t1 = sorted(texto1.replace(" ", "").lower())
        t2 = sorted(texto2.replace(" ", "").lower())
        return t1 == t2

    def contar_palabras(self, texto):
        return len(texto.split())

    def palabras_mayus(self, texto):
        return " ".join(p.capitalize() for p in texto.split())

    def eliminar_espacios_duplicados(self, texto):
        resultado = ""
        espacio_anterior = False
        for c in texto:
            if c == " ":
                if not espacio_anterior:
                    resultado += c
                espacio_anterior = True
            else:
                resultado += c
                espacio_anterior = False
        return resultado

    def es_numero_entero(self, texto):
        if not texto:
            return False
        if texto[0] in "+-":
            texto = texto[1:]
        return texto.isdigit() if texto else False

    def cifrar_cesar(self, texto, desplazamiento):
        resultado = ""
        for c in texto:
            if c.isupper():
                resultado += chr((ord(c) - 65 + desplazamiento) % 26 + 65)
            elif c.islower():
                resultado += chr((ord(c) - 97 + desplazamiento) % 26 + 97)
            else:
                resultado += c
        return resultado

    def descifrar_cesar(self, texto, desplazamiento):
        return self.cifrar_cesar(texto, -desplazamiento)

    def encontrar_subcadena(self, texto, subcadena):
        posiciones = []
        n = len(texto)
        m = len(subcadena)
        for i in range(n - m + 1):
            if texto[i:i+m] == subcadena:
                posiciones.append(i)
        return posiciones
