# TaskFlow

TaskFlow es una aplicación web simple para gestionar tareas con Flask, SQLite y JavaScript vanilla.

## Características

- Crear tareas con título, descripción, prioridad y fecha límite
- Listar tareas con estado pendiente/completada
- Marcar tareas como completadas o pendientes
- Editar y eliminar tareas
- Filtrar por estado y prioridad
- Persistencia local en SQLite

## Requisitos

- Python 3.10 o superior
- pip

## Instalación

1. Abre una terminal en la carpeta del proyecto.
2. Crea y activa un entorno virtual (opcional, pero recomendado):

```bash
python -m venv .venv
.venv\Scripts\activate
```

3. Instala las dependencias:

```bash
pip install -r requirements.txt
```

## Ejecución

Inicia la aplicación con:

```bash
python run.py
```

Luego abre tu navegador en:

```text
http://127.0.0.1:5000
```

## Base de datos

La base de datos SQLite se crea automáticamente la primera vez que ejecutas la aplicación en la ruta:

```text
instance/taskflow.db
```

## Pruebas

Para ejecutar las pruebas:

```bash
python -m pytest -q
```
