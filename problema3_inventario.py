# Programa de control de inventario

# Matriz de articulos
inventario = [
    ["A001", "Teclado", 8, 15],
    ["A002", "Mouse", 20, 10],
    ["A003", "Monitor", 3, 8],
    ["A004", "Audifonos", 5, 12],
    ["A005", "Memoria USB", 25, 10]
]

# Funcion para calcular la cantidad a solicitar
def calcular_reabastecimiento(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0

    return cantidad


# Mostrar resultados
print("===================================")
print("       CONTROL DE INVENTARIO")
print("===================================")

for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_reabastecimiento(
        stock_actual, stock_minimo
    )

    print("\nCodigo:", codigo)
    print("Articulo:", nombre)
    print("Stock actual:", stock_actual)
    print("Stock minimo:", stock_minimo)
    print("Cantidad a solicitar:", cantidad)

    input("\nPresiona ENTER para cerrar el programa...")
    

    

print("\nProceso finalizado.")
