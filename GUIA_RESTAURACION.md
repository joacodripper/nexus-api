# 🚀 Guía de Restauración de Nexus API (Post-Formateo)

Esta guía contiene los pasos exactos para volver a poner en marcha el backend de Nexus en una computadora recién formateada o en un nuevo entorno.

---

## 1. Requisitos previos
* **Git**: [git-scm.com](https://git-scm.com/)
* **Python 3.10+**: Asegúrate de marcar *"Add Python to PATH"* durante la instalación.

---

## 2. Clonar el repositorio
Abre una terminal (PowerShell o Git Bash) en la carpeta donde guardas tus proyectos:
```bash
git clone https://github.com/joacodripper/nexus-api.git
cd nexus-api
```

---

## 3. Crear y activar el entorno virtual
```bash
# Crear entorno virtual
python -m venv venv

# Activar en Windows (PowerShell)
.\venv\Scripts\Activate.ps1

# O si usas Git Bash / CMD:
source venv/Scripts/activate  # Git Bash
venv\Scripts\activate.bat     # CMD
```

---

## 4. Instalar dependencias
```bash
pip install -r requirements.txt
```

---

## 5. Variables de entorno (Opcional en desarrollo)
Si necesitas personalizar claves o debug, puedes copiar el archivo de ejemplo:
```bash
cp .env.example .env
```
*(Por defecto, para desarrollo local ya cuenta con valores de respaldo preconfigurados).*

---

## 6. Aplicar migraciones a la base de datos
```bash
python manage.py migrate
```

*(Opcional) Si quieres crear un usuario administrador para entrar a `/admin`:*
```bash
python manage.py createsuperuser
```

---

## 7. Levantar el servidor
```bash
python manage.py runserver
```
* **API URL:** http://localhost:8000
* **Admin:** http://localhost:8000/admin
