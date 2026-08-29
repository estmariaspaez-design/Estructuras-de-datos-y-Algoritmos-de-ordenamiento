class OperacionesMatrices:

    def __init__(self, matriz_a=None, matriz_b=None, vector=None):
        self.matriz_a = matriz_a
        self.matriz_b = matriz_b
        self.vector = vector
        self.resultado = None

    def suma(self):
        """Suma matriz_a + matriz_b (deben tener las mismas dimensiones)."""
        filas = len(self.matriz_a)
        columnas = len(self.matriz_a[0])
        resultado = [[0] * columnas for _ in range(filas)]
        for i in range(filas):
            for j in range(columnas):
                resultado[i][j] = self.matriz_a[i][j] + self.matriz_b[i][j]
        self.resultado = resultado

    def producto(self):
        """Producto matriz_a x matriz_b (columnas_a debe ser igual a filas_b)."""
        filas_a = len(self.matriz_a)
        columnas_a = len(self.matriz_a[0])
        columnas_b = len(self.matriz_b[0])
        resultado = [[0] * columnas_b for _ in range(filas_a)]
        for i in range(filas_a):
            for j in range(columnas_b):
                suma = 0
                for k in range(columnas_a):
                    suma += self.matriz_a[i][k] * self.matriz_b[k][j]
                resultado[i][j] = suma
        self.resultado = resultado

    def inversa(self):
        """Inversa de matriz_a (cuadrada, cualquier tamaño) por Gauss-Jordan."""
        n = len(self.matriz_a)

        
        aumentada = []
        for i in range(n):
            fila = [float(x) for x in self.matriz_a[i]]
            fila += [1.0 if i == j else 0.0 for j in range(n)]
            aumentada.append(fila)

        for i in range(n):
            
            if aumentada[i][i] == 0:
                for k in range(i + 1, n):
                    if aumentada[k][i] != 0:
                        aumentada[i], aumentada[k] = aumentada[k], aumentada[i]
                        break
                else:
                  
                    self.resultado = None
                    return

            pivote = aumentada[i][i]
            for j in range(2 * n):
                aumentada[i][j] = aumentada[i][j] / pivote

            for k in range(n):
                if k != i:
                    factor = aumentada[k][i]
                    for j in range(2 * n):
                        aumentada[k][j] -= factor * aumentada[i][j]

        self.resultado = [fila[n:] for fila in aumentada]

    def producto_vector(self):
        """Producto de matriz_a por un vector."""
        filas = len(self.matriz_a)
        columnas = len(self.matriz_a[0])
        resultado = [0] * filas
        for i in range(filas):
            suma = 0
            for j in range(columnas):
                suma += self.matriz_a[i][j] * self.vector[j]
            resultado[i] = suma
        self.resultado = resultado

    def get_resultado(self):
        return self.resultado
