# ---------------------------------------------------------
# Curso: Fundamentos de Programación
# Fase 5 - Evaluación Final
# Problema 3: Auditoría de Inventario
# ---------------------------------------------------------

# Función para calcular la cantidad de unidades que deben solicitarse
def calcular_pedido(stock_actual, stock_minimo):
    """
    Calcula la cantidad de unidades que se deben pedir.
    Si el stock actual es menor al mínimo, retorna la diferencia.
    En caso contrario, retorna 0.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


# Matriz del inventario
# [Código, Nombre, Stock Actual, Stock Mínimo]
inventario = [
    ["A001", "Teclado", 8, 15],
    ["A002", "Mouse", 20, 15],
    ["A003", "Monitor", 4, 8],
    ["A004", "Disco SSD", 10, 10],
    ["A005", "Memoria RAM", 2, 12]
]

# Título del informe
print("=" * 55)
print("        INFORME DE REABASTECIMIENTO DE INVENTARIO")
print("=" * 55)

# Recorrer la matriz del inventario
for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    # Calcular la cantidad a solicitar
    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    # Mostrar la información del artículo
    print(f"Código: {codigo}")
    print(f"Artículo: {nombre}")
    print(f"Stock actual: {stock_actual}")
    print(f"Stock mínimo: {stock_minimo}")
    print(f"Cantidad a solicitar: {cantidad_pedir} unidades")
    print("-" * 55)

print("Fin del informe.")
