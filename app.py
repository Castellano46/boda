from flask import Flask, render_template, request, redirect, jsonify, send_from_directory
from datetime import datetime, timedelta
import csv
import os

app = Flask(__name__)

# Archivo donde se guardarán los mensajes
#ARCHIVO_MENSAJES = 'mensajes.csv'
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ARCHIVO_MENSAJES = os.path.join(BASE_DIR, 'mensajes.csv')
CARPETA_MUSICA = os.path.join(BASE_DIR, 'musica')

def leer_mensajes():
    """Lee todos los mensajes del archivo CSV"""
    mensajes = []
    if os.path.exists(ARCHIVO_MENSAJES):
        with open(ARCHIVO_MENSAJES, 'r', newline='', encoding='utf-8') as archivo:
            lector = csv.DictReader(archivo)
            for fila in lector:
                mensajes.append(fila)
    return mensajes

def guardar_mensaje(nombre, mensaje):
    """Guarda un nuevo mensaje en el archivo CSV y devuelve la fecha"""
    archivo_existe = os.path.isfile(ARCHIVO_MENSAJES)
    
    # Agregar 2 horas a la hora actual
    fecha_actualizada = datetime.now() + timedelta(hours=2)
    fecha_str = fecha_actualizada.strftime('%d/%m/%Y - %H:%M:%S')

    with open(ARCHIVO_MENSAJES, 'a', newline='', encoding='utf-8') as archivo:
        campos = ['nombre', 'mensaje', 'fecha']
        escritor = csv.DictWriter(archivo, fieldnames=campos)
        
        if not archivo_existe:
            escritor.writeheader()
            
        escritor.writerow({
            'nombre': nombre,
            'mensaje': mensaje,
            'fecha': fecha_str
        })
    return fecha_str

def obtener_cancion():
    """Devuelve el nombre del primer archivo de audio disponible en la carpeta musica"""
    if os.path.isdir(CARPETA_MUSICA):
        for nombre in sorted(os.listdir(CARPETA_MUSICA)):
            if nombre.lower().endswith(('.mp3', '.ogg', '.wav', '.m4a')):
                return nombre
    return None

@app.route('/')
def index():
    """Sirve la página principal con los mensajes existentes"""
    mensajes = leer_mensajes()
    # Invertir el orden para mostrar los más recientes primero
    mensajes.reverse()
    cancion = obtener_cancion()
    return render_template('index.html', mensajes=mensajes, cancion=cancion)

@app.route('/agregar-mensaje', methods=['POST'])
def agregar_mensaje():
    """Recibe y guarda un nuevo mensaje del formulario"""
    nombre = request.form.get('nombre')
    mensaje_texto = request.form.get('mensaje')
    
    if nombre and mensaje_texto:
        fecha = guardar_mensaje(nombre, mensaje_texto)
        return jsonify({'success': True, 'nombre': nombre, 'mensaje': mensaje_texto, 'fecha': fecha})
    
    return jsonify({'success': False})

@app.route('/borrar-mensaje', methods=['POST']) 
def borrar_mensaje():
    """Borra un mensaje específico basándose en el nombre del autor"""
    try:
        nombre_a_borrar = request.form.get('nombre') 
        if not nombre_a_borrar:
            return jsonify({'success': False})
            
        mensajes = leer_mensajes()

        # Filtrar los mensajes manteniendo solo los que NO coinciden
        mensajes_actualizados = [m for m in mensajes if m['nombre'] != nombre_a_borrar]

        # Solo reescribir si hubo cambios
        if len(mensajes_actualizados) < len(mensajes):
            with open(ARCHIVO_MENSAJES, 'w', newline='', encoding='utf-8') as archivo:
                campos = ['nombre', 'mensaje', 'fecha']
                escritor = csv.DictWriter(archivo, fieldnames=campos)
                escritor.writeheader()
                escritor.writerows(mensajes_actualizados)

        return jsonify({'success': True})
    
    except Exception as e:
        print(f"Error al borrar mensaje: {e}")
        return jsonify({'success': False})

@app.route('/editar-mensaje', methods=['POST'])
def editar_mensaje():
    """Edita un mensaje existente"""
    try:
        nombre_original = request.form.get('nombre_original')
        nombre_nuevo = request.form.get('nombre')
        mensaje_nuevo = request.form.get('mensaje')
        
        if not nombre_original or not nombre_nuevo or not mensaje_nuevo:
             return jsonify({'success': False})
            
        mensajes = leer_mensajes()
        mensajes_actualizados = []
        encontrado = False
        
        for m in mensajes:
            if m['nombre'] == nombre_original and not encontrado:
                # Actualizar este mensaje
                m['nombre'] = nombre_nuevo
                m['mensaje'] = mensaje_nuevo
                # Mantener la fecha original o actualizarla si se prefiere
                # m['fecha'] = datetime.now().strftime('%d/%m/%Y - %H:%M:%S') 
                encontrado = True
            mensajes_actualizados.append(m)
            
        if encontrado:
            with open(ARCHIVO_MENSAJES, 'w', newline='', encoding='utf-8') as archivo:
                campos = ['nombre', 'mensaje', 'fecha']
                escritor = csv.DictWriter(archivo, fieldnames=campos)
                escritor.writeheader()
                escritor.writerows(mensajes_actualizados)
                
        return jsonify({'success': True, 'nombre': nombre_nuevo, 'mensaje': mensaje_nuevo})
    except Exception as e:
        print(f"Error al editar mensaje: {e}")
        return jsonify({'success': False})

@app.route('/musica/<path:filename>')
def servir_musica(filename):
    """Sirve los archivos de audio desde la carpeta musica"""
    return send_from_directory(CARPETA_MUSICA, filename)

if __name__ == '__main__':
    app.run(debug=True)