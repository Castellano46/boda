# Ignacio y Lucía — Web de Boda

Aplicación web en Flask para la boda de Ignacio y Lucía, con cuenta regresiva, información del evento y un libro de firmas guardado en `mensajes.csv`.

## Requisitos

- **Python 3** (probado con Python 3.13)
- **pip**

## Instalación (primera vez)

1. Abre una terminal en la carpeta del proyecto (`boda`):

   ```powershell
   cd c:\Users\Pedro\Desktop\Proyectos\Boda\boda
   ```

2. *(Opcional, recomendado)* Crea y activa un entorno virtual:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

3. Instala las dependencias:

   ```powershell
   pip install -r requirements.txt
   ```

## Cómo arrancar la aplicación (desarrollo en Windows)

Desde la carpeta del proyecto (con el entorno virtual activado si creaste uno), ejecuta:

```powershell
python app.py
```

El servidor se iniciará en modo depuración en:

- **URL local:** http://127.0.0.1:5000

Para detener la aplicación, pulsa `Ctrl + C` en la terminal.

## Ejecución en producción (Linux / servidor con Gunicorn)

El repositorio incluye `wsgi.py` y `gunicorn` en `requirements.txt` para despliegues en sistemas tipo Unix/Linux (Nota: `gunicorn` no funciona de forma nativa en Windows):

```bash
gunicorn wsgi:app
```

## Estructura principal

- `app.py`: Aplicación Flask y rutas (`/`, `/agregar-mensaje`, `/editar-mensaje`, `/borrar-mensaje`).
- `wsgi.py`: Punto de entrada WSGI para Gunicorn.
- `mensajes.csv`: Almacenamiento local de los mensajes del libro de firmas.
- `templates/`: Plantillas HTML (`index.html`, `modals.html`).
- `static/`: Archivos estáticos (`css/styles.css`, `img/hero-bg.png`).
- `requirements.txt`: Dependencias del proyecto (`Flask`, `gunicorn`).
