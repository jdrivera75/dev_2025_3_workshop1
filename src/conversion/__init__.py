def celsius_a_fahrenheit(celsius):
    return round((celsius * 9/5) + 32, 2)

def fahrenheit_a_celsius(fahrenheit):
    return round((fahrenheit - 32) * 5/9, 2)

def metros_a_pies(metros):
    return round(metros * 3.28084, 2)

def pies_a_metros(pies):
    return round(pies * 0.3048, 2)

def decimal_a_binario(decimal):
    return bin(decimal)[2:]

def binario_a_decimal(binario):
    return int(binario, 2)

def decimal_a_romano(numero):
    valores = [
        (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
        (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
        (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")
    ]
    resultado = ""
    for valor, simbolo in valores:
        while numero >= valor:
            resultado += simbolo
            numero -= valor
    return resultado

def romano_a_decimal(romano):
    valores = {
        "I": 1, "V": 5, "X": 10, "L": 50,
        "C": 100, "D": 500, "M": 1000
    }
    total = 0
    i = 0
    while i < len(romano):
        if i+1 < len(romano) and valores[romano[i]] < valores[romano[i+1]]:
            total += valores[romano[i+1]] - valores[romano[i]]
            i += 2
        else:
            total += valores[romano[i]]
            i += 1
    return total

def texto_a_morse(texto):
    morse_dict = {
        "A": ".-", "B": "-...", "C": "-.-.", "D": "-..", "E": ".",
        "F": "..-.", "G": "--.", "H": "....", "I": "..", "J": ".---",
        "K": "-.-", "L": ".-..", "M": "--", "N": "-.", "O": "---",
        "P": ".--.", "Q": "--.-", "R": ".-.", "S": "...", "T": "-",
        "U": "..-", "V": "...-", "W": ".--", "X": "-..-", "Y": "-.--",
        "Z": "--..",
        "0": "-----", "1": ".----", "2": "..---", "3": "...--",
        "4": "....-", "5": ".....", "6": "-....", "7": "--...",
        "8": "---..", "9": "----."
    }
    texto = texto.upper()
    return " ".join(morse_dict[char] for char in texto if char in morse_dict)

def morse_a_texto(morse):
    morse_dict = {
        ".-": "A", "-...": "B", "-.-.": "C", "-..": "D", ".": "E",
        "..-.": "F", "--.": "G", "....": "H", "..": "I", ".---": "J",
        "-.-": "K", ".-..": "L", "--": "M", "-.": "N", "---": "O",
        ".--.": "P", "--.-": "Q", ".-.": "R", "...": "S", "-": "T",
        "..-": "U", "...-": "V", ".--": "W", "-..-": "X", "-.--": "Y",
        "--..": "Z",
        "-----": "0", ".----": "1", "..---": "2", "...--": "3",
        "....-": "4", ".....": "5", "-....": "6", "--...": "7",
        "---..": "8", "----.": "9"
    }
    return "".join(morse_dict[code] for code in morse.split() if code in morse_dict)
