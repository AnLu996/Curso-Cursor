import pandas as pd
import random
from datetime import datetime, timedelta

def generar_datos_ventas(num_registros=100, archivo_salida='ventas.csv'):
    """
    Genera datos sintéticos de ventas y los guarda en un CSV.
    
    Parámetros:
    - num_registros: Número de registros a generar (default: 100)
    - archivo_salida: Nombre del archivo CSV de salida (default: 'ventas.csv')
    """
    
    # Lista de productos
    productos = [
        'Laptop Dell', 'Laptop HP', 'Laptop Lenovo',
        'Mouse Inalámbrico', 'Teclado Mecánico', 'Monitor 27"',
        'Webcam HD', 'Auriculares Bluetooth', 'Altavoz USB',
        'Tablet Samsung', 'Smartphone Xiaomi', 'Smartwatch',
        'Impresora HP', 'Escáner Epson', 'Proyector BenQ',
        'Disco Duro Externo 1TB', 'SSD 500GB', 'Memoria RAM 8GB',
        'Cámara Canon', 'Micrófono Blue Yeti'
    ]
    
    # Fechas: últimos 30 días
    fecha_inicio = datetime.now() - timedelta(days=30)
    
    datos = []
    
    for i in range(num_registros):
        # Fecha aleatoria en los últimos 30 días
        dias_aleatorios = random.randint(0, 30)
        fecha = fecha_inicio + timedelta(days=dias_aleatorios)
        fecha_str = fecha.strftime('%Y-%m-%d')
        
        # Producto aleatorio
        producto = random.choice(productos)
        
        # Cantidad aleatoria (1 a 5 unidades)
        cantidad = random.randint(1, 5)
        
        # Precio base por producto (precio unitario)
        precios_base = {
            'Laptop Dell': 899.99, 'Laptop HP': 749.99, 'Laptop Lenovo': 699.99,
            'Mouse Inalámbrico': 25.99, 'Teclado Mecánico': 89.99, 'Monitor 27"': 299.99,
            'Webcam HD': 59.99, 'Auriculares Bluetooth': 79.99, 'Altavoz USB': 45.99,
            'Tablet Samsung': 349.99, 'Smartphone Xiaomi': 299.99, 'Smartwatch': 199.99,
            'Impresora HP': 129.99, 'Escáner Epson': 149.99, 'Proyector BenQ': 449.99,
            'Disco Duro Externo 1TB': 69.99, 'SSD 500GB': 89.99, 'Memoria RAM 8GB': 49.99,
            'Cámara Canon': 599.99, 'Micrófono Blue Yeti': 129.99
        }
        
        precio_base = precios_base.get(producto, 100.00)
        # Añadir variación del precio (±10%)
        variacion = random.uniform(-0.1, 0.1)
        precio = round(precio_base * (1 + variacion), 2)
        
        datos.append({
            'fecha': fecha_str,
            'producto': producto,
            'cantidad': cantidad,
            'precio': precio
        })
    
    # Crear DataFrame
    df = pd.DataFrame(datos)
    
    # Ordenar por fecha
    df = df.sort_values('fecha').reset_index(drop=True)
    
    # Guardar en CSV
    df.to_csv(archivo_salida, index=False, encoding='utf-8')
    
    print(f"✓ Datos generados exitosamente: {num_registros} registros")
    print(f"✓ Archivo guardado: {archivo_salida}")
    print(f"\nPrimeras 5 filas:")
    print(df.head().to_string(index=False))
    print(f"\nResumen estadístico:")
    print(f"  - Total de registros: {len(df)}")
    print(f"  - Productos únicos: {df['producto'].nunique()}")
    print(f"  - Rango de fechas: {df['fecha'].min()} a {df['fecha'].max()}")
    print(f"  - Ingresos totales: ${(df['cantidad'] * df['precio']).sum():,.2f}")
    
    return df

if __name__ == '__main__':
    # Generar 100 registros por defecto
    df = generar_datos_ventas(num_registros=100, archivo_salida='ventas.csv')
