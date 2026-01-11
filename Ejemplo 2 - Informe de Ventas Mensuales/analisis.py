# 1. Cargar datos del CSV
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('ventas.csv')
# Convertir la columna fecha a datetime
df['fecha'] = pd.to_datetime(df['fecha'])
print("Datos cargados:")
print(df.head())

# 2. Calcular ventas totales por mes
# Crear una columna de mes
df['mes'] = df['fecha'].dt.to_period('M')

ventas_por_mes = df.groupby('mes').apply(lambda d: (d['cantidad'] * d['precio']).sum())

ventas_por_mes = ventas_por_mes.sort_index()

print("\nVentas por mes:")
print(ventas_por_mes)
print(ventas_por_mes.to_frame())

# 3. Determinar producto más vendido vs. producto con mayor ingresos
# Calcular ingresos primero
df['ingreso'] = df['cantidad'] * df['precio']

ventas_prod = df.groupby('producto').agg({
    'cantidad': 'sum',
    'ingreso': 'sum'
})

mas_vendido = ventas_prod['cantidad'].idxmax()
mayor_ingreso = ventas_prod['ingreso'].idxmax()

print(f"\nProducto más vendido en unidades: {mas_vendido} (total {ventas_prod.loc[mas_vendido, 'cantidad']})")
print(f"Producto con mayores ingresos: {mayor_ingreso} (total {ventas_prod.loc[mayor_ingreso, 'ingreso']:.2f} €)")

# 4. Graficar ventas por mes
# Si ventas_por_mes es index Period, convertir a str para mejor manejo
ventas_por_mes.index = ventas_por_mes.index.astype(str)

plt.figure(figsize=(6,4))
ventas_por_mes.plot(kind='bar')
plt.title("Ventas por Mes")
plt.xlabel("Mes")
plt.ylabel("Ventas (€)")
plt.tight_layout()
plt.savefig("ventas_por_mes.png")
plt.show()

# 5. Graficar top 5 productos por ingresos
top5 = ventas_prod.nlargest(5, 'ingreso')

plt.figure(figsize=(6,4))
plt.bar(top5.index, top5['ingreso'])
plt.title("Top 5 Productos por Ingresos")
plt.ylabel("Ingresos (€)")
plt.xlabel("Producto")
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig("top5_productos.png")
plt.show()
