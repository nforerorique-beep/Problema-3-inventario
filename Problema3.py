# R1: Crear la matriz con 6 artículos generales
# [Nombre, Stock Actual, Stock Mínimo]
matriz = [
    ["Artículo 1", 8, 15],
    ["Artículo 2", 20, 10],
    ["Artículo 3", 5, 12],
    ["Artículo 4", 3, 10],
    ["Artículo 5", 18, 18],
    ["Artículo 6", 2, 5]
]

# R2: Función para calcular cantidad a pedir
def calcular_cantidad_pedir(actual, minimo):
    # R3: Comparar si hay que pedir
    if actual < minimo:
        pedir = minimo - actual
    else:
        pedir = 0
    return pedir

# FOR: Recorrer la matriz artículo por artículo
for fila in matriz:
    nombre = fila[0]
    actual = fila[1]
    minimo = fila[2]

    pedir = calcular_cantidad_pedir(actual, minimo)

    # R4: Mostrar resultado
    print(nombre, "- Pedir", pedir)
