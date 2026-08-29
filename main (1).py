import random
from matrices import OperacionesMatrices
def _mezclar(lista, inicio, medio, fin):
    izquierda = lista[inicio:medio + 1]
    derecha = lista[medio + 1:fin + 1]
    i = j = 0
    k = inicio
    while i < len(izquierda) and j < len(derecha):
        if izquierda[i] <= derecha[j]:
            lista[k] = izquierda[i]
            i += 1
        else:
            lista[k] = derecha[j]
            j += 1
        k += 1
    while i < len(izquierda):
        lista[k] = izquierda[i]
        i += 1
        k += 1
    while j < len(derecha):
        lista[k] = derecha[j]
        j += 1
        k += 1


def _mergesort_rec(lista, inicio, fin):
    if inicio < fin:
        medio = (inicio + fin) // 2
        _mergesort_rec(lista, inicio, medio)
        _mergesort_rec(lista, medio + 1, fin)
        _mezclar(lista, inicio, medio, fin)


class Ordenamiento:
   
    def __init__(self, datos=None):
        self.datos = list(datos) if datos else []
        self.resultado = None

    def burbuja(self):
        lista = self.datos.copy()
        n = len(lista)
        for j in range(n - 1):
            for i in range(n - j - 1):
                if lista[i] > lista[i + 1]:
                    lista[i], lista[i + 1] = lista[i + 1], lista[i]
        self.resultado = lista

    def insercion(self):
        lista = self.datos.copy()
        for j in range(1, len(lista)):
            clave = lista[j]
            i = j - 1
            while i >= 0 and lista[i] > clave:
                lista[i + 1] = lista[i]
                i -= 1
            lista[i + 1] = clave
        self.resultado = lista

    def seleccion(self):
        lista = self.datos.copy()
        n = len(lista)
        for i in range(n - 1):
            idx_min = i
            for j in range(i + 1, n):
                if lista[j] < lista[idx_min]:
                    idx_min = j
            lista[i], lista[idx_min] = lista[idx_min], lista[i]
        self.resultado = lista

    def merge_sort(self):
        lista = self.datos.copy()
        _mergesort_rec(lista, 0, len(lista) - 1)
        self.resultado = lista

    def sort_python(self):
        self.resultado = sorted(self.datos)

    def get_resultado(self):
        return self.resultado


def leer_entero(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("  Por favor ingrese un número entero válido.")


def leer_flotante(mensaje):
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("  Por favor ingrese un número válido.")


def leer_matriz(nombre, filas, columnas):
    print(f"Ingrese los valores de la matriz {nombre} ({filas}x{columnas}):")
    matriz = []
    for i in range(filas):
        fila = []
        for j in range(columnas):
            valor = leer_flotante(f"  {nombre}[{i}][{j}]: ")
            fila.append(valor)
        matriz.append(fila)
    return matriz


def leer_vector(tam):
    vector = []
    for i in range(tam):
        vector.append(leer_flotante(f"  v[{i}]: "))
    return vector


def imprimir_matriz(m):
    if m is None:
        print("  La matriz no tiene inversa (es singular).")
        return
    for fila in m:
        print("  " + str(["{:.3f}".format(x) for x in fila]))


def imprimir_vector(v):
    print("  " + str(["{:.3f}".format(x) for x in v]))

def menu_matrices():
    while True:
        print("\n--- Submenú: Operaciones con matrices (3.1) ---")
        print("1. Suma de matrices")
        print("2. Producto de matrices")
        print("3. Inversa de una matriz")
        print("4. Producto de una matriz por un vector")
        print("5. Volver al menú principal")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            filas = leer_entero("Filas: ")
            columnas = leer_entero("Columnas: ")
            a = leer_matriz("A", filas, columnas)
            b = leer_matriz("B", filas, columnas)
            op = OperacionesMatrices(matriz_a=a, matriz_b=b)
            op.suma()
            print("Resultado A + B:")
            imprimir_matriz(op.get_resultado())

        elif opcion == "2":
            filas_a = leer_entero("Filas de A: ")
            columnas_a = leer_entero("Columnas de A (= filas de B): ")
            columnas_b = leer_entero("Columnas de B: ")
            a = leer_matriz("A", filas_a, columnas_a)
            b = leer_matriz("B", columnas_a, columnas_b)
            op = OperacionesMatrices(matriz_a=a, matriz_b=b)
            op.producto()
            print("Resultado A x B:")
            imprimir_matriz(op.get_resultado())

        elif opcion == "3":
            n = leer_entero("Tamaño de la matriz cuadrada (n x n): ")
            a = leer_matriz("A", n, n)
            op = OperacionesMatrices(matriz_a=a)
            op.inversa()
            print("Matriz inversa de A:")
            imprimir_matriz(op.get_resultado())

        elif opcion == "4":
            filas = leer_entero("Filas de la matriz: ")
            columnas = leer_entero("Columnas de la matriz (= tamaño del vector): ")
            a = leer_matriz("A", filas, columnas)
            v = leer_vector(columnas)
            op = OperacionesMatrices(matriz_a=a, vector=v)
            op.producto_vector()
            print("Resultado A x v:")
            imprimir_vector(op.get_resultado())

        elif opcion == "5":
            break
        else:
            print("Opción inválida, intente de nuevo.")

def menu_ordenamiento():
    cantidad = leer_entero("¿Cuántos números aleatorios desea generar? ")
    datos = [round(random.uniform(0, 100), 2) for _ in range(cantidad)]
    print(f"Lista generada: {datos}")

    while True:
        print("\n--- Submenú: Algoritmos de ordenamiento (3.2) ---")
        print("1. Ordenar por burbuja")
        print("2. Ordenar por inserción")
        print("3. Ordenar por selección")
        print("4. Ordenar por mergesort")
        print("5. Ordenar con la función integrada de Python (sorted)"")
        print("6. Volver al menú principal")
        opcion = input("Seleccione una opción: ")

        if opcion in ("1", "2", "3", "4", "5"):
            ordenador = Ordenamiento(datos)
            if opcion == "1":
                ordenador.burbuja()
                nombre = "Burbuja"
            elif opcion == "2":
                ordenador.insercion()
                nombre = "Inserción"
            elif opcion == "3":
                ordenador.seleccion()
                nombre = "Selección"
            elif opcion == "4":
                ordenador.merge_sort()
                nombre = "Mergesort"
            else:
                ordenador.sort_python()
                nombre = "sort() de Python"
            print(f"Resultado ({nombre}): {ordenador.get_resultado()}")

        elif opcion == "6":
            break
        else:
            print("Opción inválida, intente de nuevo.")

def menu_principal():
    while True:
        print("\n===== MENÚ PRINCIPAL =====")
        print("1. Operaciones con matrices (3.1)")
        print("2. Algoritmos de ordenamiento (3.2)")
        print("3. Salir")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            menu_matrices()
        elif opcion == "2":
            menu_ordenamiento()
        elif opcion == "3":
            print("Programa finalizado.")
            break
        else:
            print("Opción inválida, intente de nuevo.")


if __name__ == "__main__":
    menu_principal()
