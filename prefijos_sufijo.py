class Pila:
    def __init__(self):
        self.items = []
    def esta_vacia(self):
        return len(self.items) == 0
    def apilar(self, x):
        self.items.append(x)
    def desapilar(self):
        return self.items.pop()
    def cima(self):
        return self.items[-1]

def tipo_notacion(expresion):
    tokens = expresion.split()
    operadores = set(['+', '-', '*', '/', '^'])

    if tokens[0] in operadores:
        return "Prefija"
    elif tokens[-1] in operadores:
        return "Posfija"
    else:
        return "Infija"

def prefija_a_infija(expresion):
    pila = Pila()
    operadores = set(['+', '-', '*', '/', '^'])
    tokens = expresion.split()[::-1]

    for token in tokens:
        if token not in operadores:
            pila.apilar(token)
        else:
            op1 = pila.desapilar()
            op2 = pila.desapilar()
            pila.apilar(f"( {op1} {token} {op2} )")
    return pila.cima()

def posfija_a_infija(expresion):
    pila = Pila()
    operadores = set(['+', '-', '*', '/', '^'])
    tokens = expresion.split()

    for token in tokens:
        if token not in operadores:
            pila.apilar(token)
        else:
            op2 = pila.desapilar()
            op1 = pila.desapilar()
            pila.apilar(f"( {op1} {token} {op2} )")
    return pila.cima()

def infija_a_posfija(expresion):
    precedencia = {'+':1, '-':1, '*':2, '/':2, '^':3}
    salida = []
    pila = []

    for token in expresion.split():
        if token.isalnum():
            salida.append(token)
        elif token == '(':
            pila.append(token)
        elif token == ')':
            while pila and pila[-1] != '(':
                salida.append(pila.pop())
            pila.pop()
        else:
            while pila and pila[-1] != '(' and precedencia.get(token, 0) <= precedencia.get(pila[-1], 0):
                salida.append(pila.pop())
            pila.append(token)
    while pila:
        salida.append(pila.pop())
    return ' '.join(salida)

def infija_a_prefija(expresion):
    tokens = expresion.split()[::-1]
    for i in range(len(tokens)):
        if tokens[i] == '(':
            tokens[i] = ')'
        elif tokens[i] == ')':
            tokens[i] = '('
    invertida = ' '.join(tokens)
    posfija = infija_a_posfija(invertida)
    return ' '.join(posfija.split()[::-1])

def prefija_a_posfija(expresion):
    infija = prefija_a_infija(expresion)
    return infija_a_posfija(infija)

def posfija_a_prefija(expresion):
    infija = posfija_a_infija(expresion)
    return infija_a_prefija(infija)

def main():
    print("=== CONVERSOR DE NOTACIONES ARITMÉTICAS ===\n")
    expresion = input("Ingrese la expresión separando con espacios (ejemplo: ( A + B ) * C ): ")
    tipo = tipo_notacion(expresion)
    print(f"\nLa notación detectada es: {tipo}\n")

    print("¿A qué notación desea convertir?")
    print("1. Prefija")
    print("2. Infija")
    print("3. Posfija")
    opcion = input("Seleccione una opción (1-3): ")

    resultado = ""
    if tipo == "Infija":
        if opcion == "1":
            resultado = infija_a_prefija(expresion)
        elif opcion == "3":
            resultado = infija_a_posfija(expresion)
        else:
            resultado = expresion

    elif tipo == "Prefija":
        if opcion == "2":
            resultado = prefija_a_infija(expresion)
        elif opcion == "3":
            resultado = prefija_a_posfija(expresion)
        else:
            resultado = expresion

    elif tipo == "Posfija":
        if opcion == "2":
            resultado = posfija_a_infija(expresion)
        elif opcion == "1":
            resultado = posfija_a_prefija(expresion)
        else:
            resultado = expresion

    print("\n=== RESULTADO FINAL ===")
    print("Notación original:", tipo)
    print("Expresión convertida:", resultado)

if __name__ == "__main__":
    main()
