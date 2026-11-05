# Nexus API

Backend de **Nexus**, una plataforma de gestión de proyectos y tareas. Construida con **Django 6 + Django REST Framework**, autenticación por **tokens** y **SQLite** por defecto.

> 📖 **¿Acabas de formatear tu PC?** Consulta la [Guía de Restauración Rápida](GUIA_RESTAURACION.md) para levantarlo paso a paso.

## Puesta en marcha rápida (desarrollo)
```bash
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Endpoints principales

| Método | Ruta | Descripción |
|---|---|---|
| POST | `/api/register/` | Crear cuenta (devuelve token) |
| POST | `/api/login/` | Iniciar sesión (devuelve token) |
| GET/POST | `/api/projects/` | Listar / crear proyectos propios |
| GET/PATCH/DELETE | `/api/projects/:id/` | Detalle / editar / borrar proyecto |
| GET/POST | `/api/tasks/` | Listar / crear tareas |
| PATCH/DELETE | `/api/tasks/:id/` | Cambiar estado / borrar tarea |
| GET | `/api/tasks/?project=:id` | Filtrar tareas por proyecto |

Todos los endpoints de proyectos y tareas requieren el header:
```
Authorization: Token <tu-token>
```
Cada usuario solo ve y modifica **sus propios** proyectos y tareas.

## Puesta en marcha (desarrollo)

```bash
# 1. Crear y activar el entorno virtual
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Linux/macOS

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. (Opcional) Variables de entorno locales
cp .env.example .env

# 4. Migrar y levantar el servidor
python manage.py migrate
python manage.py runserver
```

La API queda en `http://localhost:8000/api/`. El cliente React de Nexus la consume desde `http://localhost:5173` (configurado en CORS).

## Variables de entorno

Ver `.env.example`. En desarrollo los valores por defecto son seguros para local; **en producción (Render) son obligatorias**:

| Variable | Descripción |
|---|---|
| `SECRET_KEY` | Llave secreta de Django. ¡Nunca compartir! |
| `DJANGO_DEBUG` | `false` en producción |
| `ALLOWED_HOSTS` | Dominios permitidos, separados por coma |

## Tests

```bash
python manage.py test
```

Cubre registro, login, autenticación y el aislamiento de datos entre usuarios (nadie puede ver ni modificar proyectos ajenos).
