# Programa para contar palabras en un archivo de texto

# 1. Pedir al usuario la ruta de un archivo de texto.
archivo = input("Ingrese la ruta del archivo de texto: ")
# 2. Leer contenido del archivo
try:
    with open(archivo, 'r') as f:
        texto = f.read()
except FileNotFoundError:
    print(f"El archivo {archivo} no existe")
    exit(1)
# 3. Separar el texto en palabras
import re
palabras = re.findall(r'\b\w+\b', texto)
# 4. Contar el número total de palabras
num_palabras = len(palabras)
# 5. (Opcional) Mostrar las 10 palabras más frecuentes y su conteo.
from collections import Counter
palabras_frecuentes = Counter(palabras).most_common(10)
print(f"Las 10 palabras más frecuentes son: {palabras_frecuentes}")

