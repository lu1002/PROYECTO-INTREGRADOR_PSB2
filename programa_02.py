# Control de inventario
stock = 5
limite = 10

print("=== VERIFICACIÓN DE STOCK ===")

if stock < limite: {
    print("Stock bajo, iniciando reabastecimiento...")

    while stock < limite: {
        print("Agregando producto...")
        stock = stock + 1
        print(stock)
    }
} else: {
    print("El stock está completo")
}

print("=== FIN DE INVENTARIO ===")