class Pila:
    def __init__(self, nombre):
        self.items = []
        self.nombre = nombre  
    def esta_vacia(self):
        return len(self.items) == 0
    def apilar(self, x):
        self.items.append(x)
    def desapilar(self):
        return self.items.pop()
    def cima(self):
        return self.items[-1] if not self.esta_vacia() else None
    def mostrar(self):
        print(f"{self.nombre}: {self.items}")

def hanoi(n, origen, destino, auxiliar):
    if n == 1:
        disco = origen.desapilar()
        destino.apilar(disco)
        print(f"Mueve disco {disco} de {origen.nombre} a {destino.nombre}")
        mostrar_torres()
    else:
        hanoi(n-1, origen, auxiliar, destino)
        hanoi(1, origen, destino, auxiliar)
        hanoi(n-1, auxiliar, destino, origen)

def mostrar_torres():
    A.mostrar()
    B.mostrar()
    C.mostrar()
    print("-" * 30)

A = Pila("A")
B = Pila("B")
C = Pila("C")

A.apilar(3)
A.apilar(2)
A.apilar(1)

print("Estado inicial de las torres:")
mostrar_torres()

print("Movimientos para resolver las Torres de Hanoi:")
hanoi(3, A, C, B)

print("Estado final de las torres:")
mostrar_torres()
