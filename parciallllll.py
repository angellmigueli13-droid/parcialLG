class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierdo = None
        self.derecho = None


class ArbolBinario:
    def __init__(self):
        
        self.raiz = None

    def insertar(self, valor):
        if self.raiz is None:
            self.raiz = Nodo(valor)
        else:
            self._insertar_recursivo(self.raiz, valor)

    def _insertar_recursivo(self, nodo, valor):
        if valor < nodo.valor:
            if nodo.izquierdo is None:
                nodo.izquierdo = Nodo(valor)
            else:
                self._insertar_recursivo(nodo.izquierdo, valor)
        else:
            if nodo.derecho is None:
                nodo.derecho = Nodo(valor)
            else:
                self._insertar_recursivo(nodo.derecho, valor)

    
    def inorden(self, nodo, resultado=None):
        if resultado is None:
            resultado = []
        if nodo:
            self.inorden(nodo.izquierdo, resultado)
            resultado.append(nodo.valor)
            self.inorden(nodo.derecho, resultado)
        return resultado

    
    def preorden(self, nodo, resultado=None):
        if resultado is None:
            resultado = []
        if nodo:
            resultado.append(nodo.valor)
            self.preorden(nodo.izquierdo, resultado)
            self.preorden(nodo.derecho, resultado)
        return resultado

    
    def postorden(self, nodo, resultado=None):
        if resultado is None:
            resultado = []
        if nodo:
            self.postorden(nodo.izquierdo, resultado)
            self.postorden(nodo.derecho, resultado)
            resultado.append(nodo.valor)
        return resultado


def separador():
    print("=" * 45)


def mostrar_menu():
    separador()
    print("          ÁRBOL BINARIO DE BÚSQUEDA")
    separador()
    print("  1. Insertar letras al árbol")
    print("  2. Recorrido InOrden   (Izq → Raíz → Der)")
    print("  3. Recorrido PreOrden  (Raíz → Izq → Der)")
    print("  4. Recorrido PostOrden (Izq → Der → Raíz)")
    print("  5. Salir")
    separador()


def main():
    arbol = ArbolBinario()

    while True:
        mostrar_menu()
        opcion = input("  Elige una opción (1-5): ").strip()

        if opcion == "1":
            separador()
            entrada = input("  Ingresa letras separadas por espacios\n  (ej: F B A D C E G): ").strip().upper()
            letras = entrada.split()

            if not letras:
                print("    No ingresaste ninguna letra.")
                continue

            letras_validas = []
            for letra in letras:
                if len(letra) == 1 and letra.isalpha():
                    arbol.insertar(letra)
                    letras_validas.append(letra)
                else:
                    print(f"    '{letra}' no es una letra válida, se omitió.")

            if letras_validas:
                print(f"\n   Letras insertadas: {' → '.join(letras_validas)}")

        elif opcion == "2":
            if arbol.raiz is None:
                print("\n    El árbol está vacío. Inserta letras primero.")
            else:
                resultado = arbol.inorden(arbol.raiz)
                separador()
                print("   Recorrido InOrden:")
                print(f"     {' → '.join(resultado)}")

        elif opcion == "3":
            if arbol.raiz is None:
                print("\n    El árbol está vacío. Inserta letras primero.")
            else:
                resultado = arbol.preorden(arbol.raiz)
                separador()
                print("   Recorrido PreOrden:")
                print(f"     {' → '.join(resultado)}")

        elif opcion == "4":
            if arbol.raiz is None:
                print("\n    El árbol está vacío. Inserta letras primero.")
            else:
                resultado = arbol.postorden(arbol.raiz)
                separador()
                print("   Recorrido PostOrden:")
                print(f"     {' → '.join(resultado)}")

        elif opcion == "5":
            separador()
            print("   ¡Hasta luego!")
            separador()
            break

        else:
            print("   Opción inválida. Elige entre 1 y 5.")

        input("\n  Presiona Enter para continuar...")


if __name__ == "__main__":
    main()