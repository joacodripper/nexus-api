# Arreglos aplicados a Nexus — checklist reutilizable

> Nota práctica: cada arreglo de aquí se aplicó a **Nexus** (Django + React) y sirve de checklist para otros proyectos del mismo stack.

## 🔐 Backend — Seguridad

1. **Secretos en variables de entorno.** `SECRET_KEY`, `DJANGO_DEBUG` y `ALLOWED_HOSTS` NO se hardcodean. Se leen con `os.environ.get(...)` (fallback solo para desarrollo) y se carga un `.env` local con `python-dotenv`:
   ```python
   from dotenv import load_dotenv
   load_dotenv(BASE_DIR / '.env')
   SECRET_KEY = os.environ.get('SECRET_KEY', 'dev-only-fallback')
   DEBUG = os.environ.get('DJANGO_DEBUG', 'True').lower() == 'true'
   ALLOWED_HOSTS = os.environ.get('ALLOWED_HOSTS', 'localhost,127.0.0.1').split(',')
   ```
2. **`requirements.txt` en UTF-8/ASCII.** Un archivo guardado en UTF-16 **rompe `pip install` en Linux/Render**. Verificar con `file requirements.txt` → debe decir *"ASCII text"*. Si quedó en UTF-16, reescribirlo con `printf '...' > requirements.txt` (los editores pueden conservar la codificación original).
3. **Eliminar apps muertas/sobrantes de tutoriales.** La app `workspace` estaba en `INSTALLED_APPS` pero sin URLs conectadas, y su vista usaba `Model.objects.all()` **sin filtro de permisos** → riesgo latente de exposición. Se borró (carpeta + `INSTALLED_APPS`).
4. **Throttling DRF (anti fuerza bruta).** `AnonRateThrottle` global (`100/hour`) + `ScopedRateThrottle` con scope `'auth'` (`10/min`) en login y registro.
5. **CORS bien acotado.** `CORS_ALLOWED_ORIGINS` solo con el dominio real del frontend (Vercel) + `localhost:5173`, no `['*']`.

## 🧪 Backend — Calidad

6. **Tests con `APIClient`** cubriendo: registro devuelve token, login válido/inválido, 401 sin token, y **aislamiento entre usuarios** (un usuario no ve/edita/borra proyectos ajenos → 404).
7. **Permisos por dueño en el queryset.** `get_queryset()` filtra por `owner=self.request.user` y `perform_create()` asigna el owner. Los filtros (`?project=`) se resuelven **en el servidor**, no filtrando en el cliente.
8. **Errores en el idioma de la UI** (mensaje de login en español, no "Invalid Credentials").

## ⚛️ Frontend — React/Vite

9. **Cliente HTTP centralizado** (`src/api.js`): añade el header `Authorization: Token ...` y en **401 limpia sesión + redirige a /login** (evita que el usuario quede atascado con un token inválido).
10. **AuthContext robusto:** restaurar la sesión desde `localStorage` con **inicialización perezosa** `useState(getStoredUser)` — sin `useEffect` falso con `setState` síncrono (regla `react-hooks/set-state-in-effect`).
11. **Separar el objeto contexto del Provider** (`context/AuthContext.js` exporta el contexto; `AuthProvider.jsx` exporta el provider) → arregla `react-refresh/only-export-components`. ⚠️ **Windows:** no usar dos archivos que colisionen solo por mayúsculas (`AuthContext.jsx` vs `authContext.js`) — el filesystem los confunde y rompe el build.
12. **Patrón de fetch que pasa el lint de React 19:** dentro del `useEffect`, usar `.then()` + flag `ignore` (o `Promise.all`), no llamar `fetchData()` directo.
13. **Lint en 0:** quitar `import React` sin usar (JSX nuevo), imports muertos, código muerto (un `handleLogout` fantasma, un `App.css` vacío, íconos sin usar).
14. **Responsive móvil:** media query donde la barra lateral pasa a **barra superior sticky**; desactivar `backdrop-filter` en móvil (causa bugs).
15. **Fix pantalla en blanco al cambiar de tema (bug de repintado móvil):**
    - Clase del tema en **`<html>`** (`:root.light-theme` en CSS), no en `<body>`.
    - Forzar **reflow** tras el cambio (toggle `display:none`/`''` en dos `requestAnimationFrame`).
    - `overflow-x: clip` en `body` (no `hidden`, que dispara el bug en iOS Safari).
    - Aplicar el tema **antes del primer render** en `main.jsx`.

## 🚀 Deploy

16. **El dominio real de Render puede diferir del ejemplo** en los comentarios (p. ej. `nexus-api-backend.onrender.com` vs el ejemplo `nexus-api.onrender.com`). `ALLOWED_HOSTS` debe llevar el dominio exacto con su sufijo.
17. **Render plan free se suspende por inactividad** (responde 503 *"Service Suspended"*). Al reanudar hay que hacer **Manual Deploy → Deploy latest commit** para que tome el último push.
18. **Vercel:** `VITE_API_URL` se "hornea" en el build → si cambias la variable hay que hacer **Redeploy**. El valor debe terminar en `/api`, sin barra final.
19. **Verificar qué código está desplegado:** `curl` al login con credenciales falsas → si responde el mensaje nuevo (ej. `"Credenciales inválidas"`), el deploy nuevo está activo.
