
# Fase 5 - Fundamentos de Programación
# Problema 3: Inventario y reabastecimiento

# Matriz de inventario
# Código, nombre, stock actual y stock mínimo

inventario = [
    ["A001", "Cuadernos", 10, 20],
    ["A002", "Lápices", 30, 25],
    ["A003", "Borradores", 15, 15],
    ["A004", "Marcadores", 5, 20],
    ["A005", "Reglas", 0, 10]
]

# Función para calcular la cantidad a pedir
def calcular_reabastecimiento(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Mostrar los resultados del inventario
print("SISTEMA DE INVENTARIO Y REABASTECIMIENTO")
print("---------------------------------------")

for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_reabastecimiento(
        stock_actual, stock_minimo
    )

    print(f"Artículo: {nombre}")
    print(f"Cantidad a solicitar: {cantidad}")
    print("---------------------------------------")
