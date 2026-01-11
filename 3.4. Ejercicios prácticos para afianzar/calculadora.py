def calculadora():
    """
    Calculadora interactiva que permite realizar operaciones básicas.
    Se ejecuta hasta que el usuario escriba 'salir'.
    """
    print("=== Calculadora ===")
    print("Operaciones disponibles: suma, resta, multiplicación, división")
    print("Escribe 'salir' para terminar\n")
    
    while True:
        # Pedir operación al usuario
        operacion = input("Ingresa la operación (suma, resta, multiplicación, división, salir): ").lower().strip()
        
        # Verificar si el usuario quiere salir
        if operacion == "salir":
            print("¡Hasta luego!")
            break
        
        # Validar que la operación sea válida
        operaciones_validas = ["suma", "resta", "multiplicación", "multiplicacion", "división", "division"]
        if operacion not in operaciones_validas:
            print(f"Error: '{operacion}' no es una operación válida.\n")
            continue
        
        # Pedir los dos números
        try:
            numero1 = float(input("Ingresa el primer número: "))
            numero2 = float(input("Ingresa el segundo número: "))
        except ValueError:
            print("Error: Debes ingresar números válidos.\n")
            continue
        
        # Realizar la operación
        resultado = None
        if operacion == "suma":
            resultado = numero1 + numero2
            simbolo = "+"
        elif operacion == "resta":
            resultado = numero1 - numero2
            simbolo = "-"
        elif operacion in ["multiplicación", "multiplicacion"]:
            resultado = numero1 * numero2
            simbolo = "*"
        elif operacion in ["división", "division"]:
            if numero2 == 0:
                print("Error: No se puede dividir por cero.\n")
                continue
            resultado = numero1 / numero2
            simbolo = "/"
        
        # Mostrar el resultado
        print(f"\nResultado: {numero1} {simbolo} {numero2} = {resultado}\n")

if __name__ == "__main__":
    calculadora()