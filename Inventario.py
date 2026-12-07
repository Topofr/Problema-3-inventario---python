# Matriz de inventario
# [Codigo, Nombre, Stock actual, Stock minimo]

inventario = [
    [101, "Teclado", 5, 10],
    [102, "Mouse", 15, 10],
    [103, "Monitor", 3, 8],
    [104, "Impresora", 2, 6],
    [105, "Audifonos", 4, 12]
]

# Funcion para calcular la cantidad a pedir
def calcular_reabastecimiento(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


# Mostrar resultados
print("LISTA DE REABASTECIMIENTO")
print("-------------------------")

for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_reabastecimiento(
        stock_actual, stock_minimo
    )

    print(f"Articulo: {nombre} | Cantidad a pedir: {cantidad_pedir}")