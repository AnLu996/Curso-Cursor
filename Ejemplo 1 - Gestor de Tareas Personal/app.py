from flask import Flask, request, redirect, render_template
import json

app = Flask(__name__)

# Variables globales
siguiente_id = 1
tareas = []

def guardar_datos():
    """Guarda las tareas en el archivo JSON"""
    with open('tareas.json', 'w', encoding='utf-8') as f:
        json.dump({'siguiente_id': siguiente_id, 'tareas': tareas}, f, ensure_ascii=False, indent=2)

def cargar_datos():
    """Carga las tareas desde el archivo JSON"""
    global siguiente_id, tareas
    try:
        with open('tareas.json', 'r', encoding='utf-8') as f:
            data = json.load(f)
            tareas = data.get('tareas', [])
            # Compatibilidad: acepta 'siguiente_id' o 'ultimo_id'
            siguiente_id = data.get('siguiente_id', data.get('ultimo_id', 1))
            # Si hay tareas pero no hay ID, calcular el siguiente ID
            if tareas and siguiente_id == 1:
                siguiente_id = max(t['id'] for t in tareas) + 1
    except FileNotFoundError:
        pass
    except (json.JSONDecodeError, KeyError) as e:
        print(f"Error al cargar datos: {e}")
        tareas = []
        siguiente_id = 1

# Función para agregar tarea
def agregar_tarea(texto):
    global siguiente_id
    tarea = {
        'id': siguiente_id,
        'texto': texto,
        'hecho': False
    }
    tareas.append(tarea)
    siguiente_id += 1
    guardar_datos()
    return tarea

# Función para completar tarea por id
def completar_tarea(id):
    for tarea in tareas:
        if tarea['id'] == id:
            tarea['hecho'] = True
            guardar_datos()
            return tarea
    return None

# Función para eliminar tarea por id
def eliminar_tarea(id):
    global tareas
    tareas = [t for t in tareas if t['id'] != id]
    guardar_datos()

# Función para editar tarea por id
def editar_tarea(id, nuevo_texto):
    for tarea in tareas:
        if tarea['id'] == id:
            tarea['texto'] = nuevo_texto
            guardar_datos()
            return tarea
    return None

# Cargar datos al inicio (antes de definir rutas)
cargar_datos()

@app.route('/')
def index():
    # Ordenar tareas: incompletas primero, luego completadas
    tareas_ordenadas = sorted(tareas, key=lambda t: t['hecho'])
    return render_template('index.html', tareas=tareas_ordenadas)

@app.route('/agregar', methods=['POST'])
def agregar():
    texto_tarea = request.form.get('texto_tarea')
    if texto_tarea:
        agregar_tarea(texto_tarea)
    return redirect('/')

@app.route('/completar/<int:id>')
def completar(id):
    completar_tarea(id)
    return redirect('/')

@app.route('/eliminar/<int:id>')
def eliminar(id):
    eliminar_tarea(id)
    return redirect('/')

@app.route('/editar/<int:id>', methods=['POST'])
def editar(id):
    nuevo_texto = request.form.get('texto_editado')
    if nuevo_texto:
        editar_tarea(id, nuevo_texto)
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
