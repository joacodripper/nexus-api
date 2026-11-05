# Cómo levantar y bajar Nexus

> Todo se hace desde terminales (Git Bash / CMD). Rutas absolutas para que no dependan de la carpeta actual.

## 🖥️ LOCAL

### API (Django) — puerto 8000
```bash
# Levantar
cd "C:\Users\joaqu\Desktop\ProyectosWeb\nexus-api"
./venv/Scripts/python.exe manage.py runserver
```
- URL: **http://localhost:8000**  ·  Admin: **http://localhost:8000/admin**
- Bajar: `Ctrl + C` en esa terminal.

### Cliente (Vite) — puerto 5173
```bash
# Levantar
cd "C:\Users\joaqu\Desktop\ProyectosWeb\nexus-client"
npm run dev
```
- URL: **http://localhost:5173**
- Bajar: `Ctrl + C` en esa terminal.
- Nota: el cliente usa `VITE_API_URL` o, si no existe, el fallback `http://localhost:8000/api`. Si usas el fallback, la API debe estar corriendo.

### Verificaciones rápidas (local)
```bash
# Tests del backend
cd "C:\Users\joaqu\Desktop\ProyectosWeb\nexus-api" && ./venv/Scripts/python.exe manage.py test

# Lint del frontend
cd "C:\Users\joaqu\Desktop\ProyectosWeb\nexus-client" && npm run lint

# Build de producción del frontend
cd "C:\Users\joaqu\Desktop\ProyectosWeb\nexus-client" && npm run build
```

---

## ☁️ PRODUCCIÓN

### API (Render)
- **Dashboard:** https://dashboard.render.com → servicio **nexus-api-backend**
- **Subir un cambio:**
  1. Commitear y hacer `git push` a `main` del repo `joacodripper/nexus-api`.
  2. En Render: **Manual Deploy → Deploy latest commit** (para que tome el último push).
  3. Esperar a que pase de *Deploying* a **Live**.
- **Si quedó suspendido** (responde 503): botón **Resume Service**, luego **Manual Deploy → Deploy latest commit**.
- **Variables de entorno necesarias** (Render → Environment):
  - `SECRET_KEY` (generar con `python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"`)
  - `DJANGO_DEBUG=false`
  - `ALLOWED_HOSTS=nexus-api-backend.onrender.com` ⚠️ con `-backend`
- **Bajar/detener:** en el plan free se pausa solo por inactividad (~15 min sin uso). Para detenerla manualmente: pausar el servicio desde el dashboard. Al volver, `Resume`.

### Cliente (Vercel)
- **Dashboard:** https://vercel.com/dashboard → proyecto **nexus-client-webcl**
- **Subir un cambio:** `git push` a `main` del repo `joacodripper/nexus-client` → Vercel despliega automáticamente.
- **Si cambias `VITE_API_URL`:** después de guardar en Settings → Environment Variables, hacer **Deployments → ⋯ → Redeploy** (el valor se hornea en el build).
- Valor correcto de la variable:
  ```
  VITE_API_URL=https://nexus-api-backend.onrender.com/api
  ```
  (termina en `/api`, **sin barra final**)

---

## 🔗 URLs de referencia
| Qué | URL |
|---|---|
| Web en producción (cliente) | https://nexus-client-webcl.vercel.app |
| API en producción | https://nexus-api-backend.onrender.com |
| API root (navegable DRF) | https://nexus-api-backend.onrender.com/api/ |
| Cliente local | http://localhost:5173 |
| API local | http://localhost:8000 |
| Admin local | http://localhost:8000/admin |
