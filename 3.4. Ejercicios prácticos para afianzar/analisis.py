import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

def analizar_datos():
    """
    Lee un archivo CSV, calcula estadísticas descriptivas
    y genera un gráfico de dispersión.
    """
    # Leer el archivo CSV
    try:
        df = pd.read_csv('datos.csv')
        print("=== Datos cargados exitosamente ===\n")
        print(df.head())
        print(f"\nForma del DataFrame: {df.shape}")
        print(f"Columnas: {df.columns.tolist()}\n")
    except FileNotFoundError:
        print("Error: No se encontró el archivo 'datos.csv'")
        return
    except Exception as e:
        print(f"Error al leer el archivo: {e}")
        return
    
    # Obtener los nombres de las columnas
    col1 = df.columns[0]
    col2 = df.columns[1]
    
    # Calcular estadísticas para cada columna
    print("=" * 50)
    print("ESTADÍSTICAS DESCRIPTIVAS")
    print("=" * 50)
    
    for columna in df.columns:
        print(f"\n--- Columna: {columna} ---")
        media = df[columna].mean()
        mediana = df[columna].median()
        desviacion = df[columna].std()
        
        print(f"Media: {media:.2f}")
        print(f"Mediana: {mediana:.2f}")
        print(f"Desviación estándar: {desviacion:.2f}")
        print(f"Mínimo: {df[columna].min():.2f}")
        print(f"Máximo: {df[columna].max():.2f}")
    
    # Generar gráfico de dispersión
    print("\n" + "=" * 50)
    print("Generando gráfico de dispersión...")
    print("=" * 50)
    
    plt.figure(figsize=(10, 6))
    plt.scatter(df[col1], df[col2], alpha=0.6, s=100, color='steelblue', edgecolors='black')
    plt.xlabel(col1, fontsize=12, fontweight='bold')
    plt.ylabel(col2, fontsize=12, fontweight='bold')
    plt.title(f'Gráfico de Dispersión: {col1} vs {col2}', fontsize=14, fontweight='bold')
    plt.grid(True, alpha=0.3)
    
    # Agregar línea de tendencia
    z = np.polyfit(df[col1], df[col2], 1)
    p = np.poly1d(z)
    plt.plot(df[col1], p(df[col1]), "r--", alpha=0.8, linewidth=2, label='Línea de tendencia')
    plt.legend()
    
    plt.tight_layout()
    plt.show()
    
    print("\n¡Análisis completado!")

if __name__ == "__main__":
    analizar_datos()
