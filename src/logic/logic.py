class Logica:
    """
    Clase con métodos para realizar operaciones de lógica booleana.
    """

    def AND(self, a, b):
        """Operación lógica AND"""
        return a and b

    def OR(self, a, b):
        """Operación lógica OR"""
        return a or b

    def NOT(self, a):
        """Operación lógica NOT"""
        return not a

    def XOR(self, a, b):
        """Operación lógica XOR (OR exclusivo)"""
        return (a and not b) or (not a and b)

    def NAND(self, a, b):
        """Operación lógica NAND (NOT AND)"""
        return not (a and b)

    def NOR(self, a, b):
        """Operación lógica NOR (NOT OR)"""
        return not (a or b)

    def XNOR(self, a, b):
        """Operación lógica XNOR (NOT XOR)"""
        return not ((a and not b) or (not a and b))

    def implicacion(self, a, b):
        """Implicación lógica (a -> b)"""
        return (not a) or b

    def bi_implicacion(self, a, b):
        """Bi-implicación lógica (a <-> b)"""
        return (a and b) or (not a and not b)
