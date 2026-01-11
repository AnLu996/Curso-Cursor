"""
Organizador de Archivos
Organiza archivos en una carpeta según su extensión en categorías predefinidas.
"""
import os
from pathlib import Path

# Configurar carpeta objetivo (por defecto: Descargas del usuario)
carpeta_objetivo = Path.home() / "Downloads"

# Definir categorías de extensiones
categorias = {
    "Imagenes": [".png", ".jpg", ".jpeg", ".gif", ".bmp", ".svg", ".webp", ".ico", ".tiff", ".tif"],
    "Documentos": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".xls", ".pptx", ".ppt", ".odt", ".rtf", ".csv"],
    "Videos": [".mp4", ".avi", ".mkv", ".mov", ".wmv", ".flv", ".webm", ".m4v"],
    "Musica": [".mp3", ".wav", ".flac", ".aac", ".ogg", ".wma", ".m4a"],
    "Archivos_Comprimidos": [".zip", ".rar", ".7z", ".tar", ".gz", ".bz2"],
    "Ejecutables": [".exe", ".msi", ".deb", ".rpm", ".dmg", ".pkg", ".app"],
    "Codigo": [".py", ".js", ".html", ".css", ".java", ".cpp", ".c", ".h", ".php", ".rb", ".go", ".rs", ".sql"],
}

# Categoría predeterminada para archivos sin clasificación
categoria_predeterminada = "Otros"

# Crear mapa de extensión -> categoría
extension_a_categoria = {}
for categoria, exts in categorias.items():
    for ext in exts:
        extension_a_categoria[ext.lower()] = categoria


def organizar_archivos(carpeta= None, excluir_script=True):
    """
    Organiza los archivos de una carpeta en subcarpetas según su extensión.
    
    Parámetros:
    - carpeta: Path de la carpeta a organizar. Si es None, usa Descargas.
    - excluir_script: Si True, no mueve el script actual.
    """
    # Usar carpeta objetivo por defecto
    if carpeta is None:
        carpeta = carpeta_objetivo
    
    # Convertir a Path si es string
    carpeta = Path(carpeta)
    
    # Verificar que la carpeta existe
    if not carpeta.exists():
        print(f"❌ La carpeta '{carpeta}' no existe.")
        return
    
    if not carpeta.is_dir():
        print(f"❌ '{carpeta}' no es una carpeta.")
        return
    
    print(f"📁 Organizando archivos en: {carpeta}")
    print("-" * 60)
    
    # Listar solo archivos (no directorios)
    archivos = [f for f in carpeta.iterdir() if f.is_file()]
    
    # Filtrar el script actual si se solicita
    if excluir_script:
        archivos = [f for f in archivos if f.name != "organizar.py"]
    
    if not archivos:
        print("ℹ️  No se encontraron archivos para organizar.")
        return
    
    # Contadores para estadísticas
    movidos = 0
    errores = 0
    por_categoria = {}
    
    # Procesar cada archivo
    for archivo in archivos:
        try:
            # Obtener extensión (con punto, en minúsculas)
            ext = archivo.suffix.lower()
            
            # Determinar categoría
            categoria = extension_a_categoria.get(ext, categoria_predeterminada)
            
            # Crear ruta de destino
            destino_dir = carpeta / categoria
            destino_dir.mkdir(exist_ok=True)
            
            # Verificar si ya existe un archivo con el mismo nombre en el destino
            destino_archivo = destino_dir / archivo.name
            if destino_archivo.exists() and destino_archivo != archivo:
                # Si el archivo ya existe, añadir un sufijo numérico
                contador = 1
                nombre_base = archivo.stem
                while destino_archivo.exists():
                    nuevo_nombre = f"{nombre_base} ({contador}){ext}"
                    destino_archivo = destino_dir / nuevo_nombre
                    contador += 1
            
            # Mover el archivo
            archivo.rename(destino_archivo)
            print(f"✓ Movido: {archivo.name} → {categoria}/")
            
            # Actualizar estadísticas
            movidos += 1
            por_categoria[categoria] = por_categoria.get(categoria, 0) + 1
            
        except Exception as e:
            print(f"❌ Error al mover '{archivo.name}': {e}")
            errores += 1
    
    # Mostrar resumen
    print("-" * 60)
    print(f"✅ Proceso completado:")
    print(f"   - Archivos movidos: {movidos}")
    print(f"   - Errores: {errores}")
    print(f"\n📊 Archivos por categoría:")
    for categoria, cantidad in sorted(por_categoria.items()):
        print(f"   - {categoria}: {cantidad} archivo(s)")


def organizar_carpeta_actual():
    """Organiza archivos en la carpeta donde está el script."""
    carpeta_script = Path(__file__).parent
    print(f"🎯 Organizando carpeta actual: {carpeta_script}")
    organizar_archivos(carpeta_script, excluir_script=True)


if __name__ == '__main__':
    import sys
    
    # Permitir especificar carpeta como argumento
    if len(sys.argv) > 1:
        carpeta_destino = Path(sys.argv[1])
        organizar_archivos(carpeta_destino)
    else:
        # Por defecto, organizar la carpeta Descargas
        print("⚠️  ADVERTENCIA: Se organizarán archivos en la carpeta Descargas.")
        print("   Para organizar otra carpeta, ejecuta: python organizar.py <ruta_carpeta>")
        print("   Para organizar la carpeta actual: python organizar.py .")
        print()
        respuesta = input("¿Continuar? (s/n): ").lower()
        
        if respuesta == 's':
            organizar_archivos()
        else:
            print("Operación cancelada.")
