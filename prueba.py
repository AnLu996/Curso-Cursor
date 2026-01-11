print("Hola, Cursor")
# Este bucle imprime los números del 0 al 4 uno por línea.
for i in range(5):
    print(i)
    


# Calcular el factorial de un número dado
def factorial(n):

    # Si n es 0 o 1, devolver 1 (caso base)
    if n == 0 or n == 1:
        return 1
    # En otro caso, devolver n * factorial(n-1)
    else:
        return n * factorial(n-1)


def suma_lista(lista: list) -> int:
    """
    Suma todos los elementos de una lista de enteros.

    Args:
        lista (list): Lista de números a sumar.

    Returns:
        int: La suma de todos los elementos de la lista.
    """
    suma = 0
    for elemento in lista:
        suma += elemento
    return suma


# Crear una lista con los cuadrados de los n primeros números naturales
def cuadrados(n):
    """
    Devuelve una lista con los cuadrados de los n primeros números naturales (0 a n-1).

    Args:
        n (int): Número de elementos.

    Returns:
        list: Lista de cuadrados.
    """
    return [i**2 for i in range(n)]
def es_primo(num):
    """
    Determina si un número es primo.

    Args:
        num (int): Número a verificar.

    Returns:
        bool: True si el número es primo, False en caso contrario.
    """
    if num < 2:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True







