def calcular_precio_unitario(cantidad):
    """Determina el precio por llanta según la cantidad comprada"""
    if cantidad < 5:
        return 35000
    elif 5 <= cantidad <= 10:
        return 40000
    else:
        return 45000

def main():
    print("══════════════════════════════════════════")
    print("  SISTEMA DE FACTURACIÓN - RUEDA FÁCIL")
    print("══════════════════════════════════════════")
    
    # Validación del número de clientes
    while True:
        try:
            num_clientes = int(input("\n► Número total de clientes: "))
            if num_clientes > 0:
                break
            print("❌ Error: Ingrese un número positivo")
        except ValueError:
            print("❌ Error: Debe ser un número entero")

    # Procesamiento de cada cliente
    for cliente in range(1, num_clientes + 1):
        print(f"\n――――――――――――――――――――――――――――――――――――――")
        print(f" CLIENTE {cliente}/{num_clientes}")
        print("――――――――――――――――――――――――――――――――――――――")
        
        # Validación de llantas compradas
        while True:
            try:
                llantas = int(input("► Cantidad de llantas compradas: "))
                if llantas > 0:
                    break
                print("❌ Error: La cantidad debe ser positiva")
            except ValueError:
                print("❌ Error: Ingrese un número válido")

        # Cálculo de facturación
        precio = calcular_precio_unitario(llantas)
        total = llantas * precio
        
        # Resultados formateados
        print("\n═ RESUMEN DE COMPRA ═")
        print(f"• Precio unitario: ${precio:,}")
        print(f"• Total a pagar:   ${total:,}")
    
    print("\n══════════════════════════════════════════")
    print("   PROCESO DE FACTURACIÓN COMPLETADO")
    print("══════════════════════════════════════════")

if __name__ == "__main__":
    main()