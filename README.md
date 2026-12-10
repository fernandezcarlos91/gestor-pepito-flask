<div align="center">

# 🚀 Gestor Pepito

**Plataforma web integral de organización, productividad multinegocio y asistencia inteligente con IA**

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0.3-000000?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![MySQL / TiDB](https://img.shields.io/badge/MySQL_8_%7C_TiDB-4479A1?style=for-the-badge&logo=mysql&logoColor=white)](https://www.mysql.com/)
[![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-7952B3?style=for-the-badge&logo=bootstrap&logoColor=white)](https://getbootstrap.com/)
[![Groq AI](https://img.shields.io/badge/Pepito_IA-Groq_Cloud-F55036?style=for-the-badge)](https://console.groq.com/)
[![Google Calendar](https://img.shields.io/badge/Google_Calendar-OAuth2-4285F4?style=for-the-badge&logo=googlecalendar&logoColor=white)](https://developers.google.com/calendar)
[![Versión](https://img.shields.io/badge/Versi%C3%B3n-1.0.0-10B981?style=for-the-badge)](#)

[📖 Manual de Usuario](Documentacion/MANUAL_DE_USUARIO.md) · [📄 Informe Técnico](Documentacion/INFORME_TECNICO.md) · [📸 Galería de Capturas](#-galería-de-capturas) · [⚙️ Instalación](#-instalación-y-ejecución-local)

<br />

<img src="Documentacion/Capturas/02_Panel%20Principal.png" alt="Panel Principal de Gestor Pepito" width="820" />

*Vista del Panel Principal (Dashboard) con métricas en tiempo real, resumen por emprendimiento y tareas prioritarias.*

</div>

---

## 📌 Acerca del Proyecto

**Gestor Pepito** es una aplicación web desarrollada en el marco del **Proyecto Integrador de Aprendizaje más Servicio (A+S)** del **CFT Estatal de la Región del Maule** para apoyar la gestión operativa de la socia comunitaria **Marcia Guzmán**.

La plataforma centraliza en un único espacio de trabajo visual, responsivo y fácil de usar la planificación diaria de múltiples emprendimientos, combinando seguimiento de tareas y subtareas, calendario mensual sincronizado con **Google Calendar** y un asistente conversacional con Inteligencia Artificial (**Pepito IA**).

### Emprendimientos Base Configurados

El sistema incluye carga inicial (*seed*) para las tres unidades productivas de la socia comunitaria y permite además crear libremente nuevos emprendimientos o proyectos:

| Emprendimiento | Color Distintivo | Rubro / Naturaleza | Estructura |
| :--- | :---: | :--- | :--- |
| **El Rinconcito de Emiliano** | `#F59E0B` (Ámbar) | Tienda comercial consolidada de venta de productos (desde 2016). | Persona Natural |
| **Tierra de Bichos** | `#10B981` (Esmeralda) | Proyecto educativo-recreativo y de divulgación en torno al mundo de los insectos y la naturaleza. | Emijuedu SpA |
| **Gigantos Juegos** | `#6366F1` (Índigo) | Arriendo itinerante de juegos gigantes de madera para celebraciones, empresas y colegios. | Emijuedu SpA |

---

## ✨ Características Principales

- **📊 Panel de Control (Dashboard):** Indicadores en tiempo real de tareas pendientes, en progreso, urgentes / vencen hoy y completadas, junto con accesos rápidos.
- **🗂️ Gestión Multinegocio (Emprendimientos):** Identificación visual por color hexadecimal, catálogo de **24 íconos vectoriales** y regla de **Borrado Seguro** que impide eliminar proyectos con tareas asociadas.
- **✅ Tareas y Checklists Interactivos:** Prioridades, estados, fechas límite, filtros combinados y **subtareas con progreso porcentual** actualizables en vivo vía AJAX (`fetch`) sin recargar la página.
- **🤖 Asistente Inteligente «Pepito IA»:** Impulsado por **Groq Cloud** (`openai/gpt-oss-20b` con respaldo automático), lee el contexto real de los emprendimientos y tareas pendientes, responde consultas y **crea tareas directamente en la base de datos** desde lenguaje natural.
- **📅 Calendario Mensual y Google Calendar:** Cuadrícula mensual interactiva filtrable por emprendimiento y sincronización OAuth2 con la agenda de Google.
- **🎨 Personalización y Diseño Mobile-First:** **5 temas visuales dinámicos** (*Corporativo, Océano, Bosque, Atardecer y Emprendedora*), foto de perfil almacenada como Base64 en base de datos y navegación móvil adaptable con *Offcanvas*.

---

## 📸 Galería de Capturas

Recorrido visual por los módulos principales de **Gestor Pepito** (las imágenes se encuentran organizadas en [`Documentacion/Capturas/`](Documentacion/Capturas/)).

### 🔐 1. Acceso al Sistema

Pantalla de inicio de sesión limpia y enfocada en accesibilidad, con soporte para sesión persistente (*"Mantener mi sesión iniciada"*), alertas contextuales y registro de nuevas cuentas.

<div align="center">
  <img src="Documentacion/Capturas/01_inicio.png" alt="Pantalla de Inicio de Sesión de Gestor Pepito" width="340" />
</div>

<br />

### 🗂️ 2. Emprendimientos y Personalización Visual

Cada proyecto cuenta con tarjeta de resumen, contador de pendientes, bloqueo de borrado seguro y formulario de personalización con selector de color HEX y grilla interactiva de 24 íconos.

<table>
  <tr>
    <td align="center" width="50%">
      <img src="Documentacion/Capturas/03_Emprendimientos%20o%20Proeyctos.png" alt="Listado de Emprendimientos o Proyectos" width="380" />
      <br />
      <sub><strong>Listado de Emprendimientos</strong> — Tarjetas con color distintivo, métricas y borrado seguro</sub>
    </td>
    <td align="center" width="50%">
      <img src="Documentacion/Capturas/04_Personalizaci%C3%B3n%20de%20Proyectos.png" alt="Personalización de Proyectos" width="380" />
      <br />
      <sub><strong>Personalización de Proyectos</strong> — Selector de color HEX, slug automático y 24 íconos</sub>
    </td>
  </tr>
</table>

<br />

### ✅ 3. Creación de Tareas y Checklist Interactivo

Formulario estructurado para asignar prioridades, fechas límite y pasos ordenables, junto con un modal interactivo de subtareas con barra de progreso en tiempo real y adición rápida.

<table>
  <tr>
    <td align="center" width="50%">
      <img src="Documentacion/Capturas/05_Creaci%C3%B3n%20de%20tareas%20y%20sub%20tareas.png" alt="Creación de Tareas y Subtareas" width="100%" />
      <br />
      <sub><strong>Nueva Tarea</strong> — Prioridad, estado, fecha límite y lista dinámica de subtareas</sub>
    </td>
    <td align="center" width="50%">
      <img src="Documentacion/Capturas/06_Checklist%20interactivo.png" alt="Checklist interactivo de subtareas" width="100%" />
      <br />
      <sub><strong>Checklist Interactivo</strong> — Progreso en tiempo real y alta rápida de subtareas vía AJAX</sub>
    </td>
  </tr>
</table>

<br />

### 🤖 4. Asistente Inteligente «Pepito IA»

Interfaz conversacional con historial de hilos, panel de contexto activo (proyectos y tareas del usuario) y sugerencias rápidas para consultar urgencias o crear tareas mediante lenguaje natural.

<div align="center">
  <img src="Documentacion/Capturas/07_Asistente%20Inteligente%20%C2%ABPepito%20IA%C2%BB.png" alt="Asistente Inteligente Pepito IA" width="100%" />
</div>

<br />

### 📅 5. Calendario Mensual y Sincronización con Google Calendar

Vista mensual con navegación entre meses, filtro por emprendimiento, indicador de conexión OAuth2 y sincronización directa de tareas con vencimiento hacia Google Calendar.

<div align="center">
  <img src="Documentacion/Capturas/08_Calendario%20Mensual%20y%20Sincronizaci%C3%B3n%20con%20Google.png" alt="Calendario Mensual y Sincronización con Google" width="100%" />
</div>

<br />

### 🎨 6. Ajustes, Temas Visuales y Perfil

Selección en vivo entre 5 paletas cromáticas persistentes por usuario, carga de foto de perfil (PNG/JPG/WEBP hasta 2 MB guardada en Base64), actualización de datos y cambio seguro de contraseña.

<div align="center">
  <img src="Documentacion/Capturas/09_Ajustes%2C%20Temas%20Visuales%20y%20Perfil.png" alt="Ajustes, Temas Visuales y Perfil" width="100%" />
</div>

---

## 📚 Documentación del Proyecto

Toda la documentación formal del proyecto se encuentra centralizada en la carpeta [`Documentacion/`](Documentacion/):

| Documento | Descripción | Enlace |
| :--- | :--- | :--- |
| **📘 Manual de Usuario** | Guía paso a paso con lenguaje cercano para operar todos los módulos, preguntas frecuentes y buenas prácticas multinegocio. | [`Documentacion/MANUAL_DE_USUARIO.md`](Documentacion/MANUAL_DE_USUARIO.md) |
| **📄 Informe Técnico** | Arquitectura de software, diagramas Mermaid, modelo relacional, catálogo de endpoints HTTP, seguridad OWASP y topología cloud. | [`Documentacion/INFORME_TECNICO.md`](Documentacion/INFORME_TECNICO.md) |
| **🖼️ Capturas de Pantalla** | Colección de capturas funcionales de cada módulo de la aplicación. | [`Documentacion/Capturas/`](Documentacion/Capturas/) |

---

## 🛠️ Stack Tecnológico

| Capa | Tecnologías |
| :--- | :--- |
| **Backend** | Python 3.11+, Flask 3.0.3 (Application Factory + Blueprints), Flask-Login, Werkzeug, Gunicorn |
| **Base de Datos** | MySQL 8.0 / TiDB Cloud Serverless, Flask-SQLAlchemy, Flask-Migrate (Alembic), PyMySQL |
| **Frontend** | Server-Side Rendering con Jinja2, Bootstrap 5.3, Bootstrap Icons, CSS Variables (`data-theme`), JavaScript nativo (`fetch`) |
| **Inteligencia Artificial** | Groq Cloud API (`groq`, modelo principal `openai/gpt-oss-20b` con fallbacks) y soporte legado para Google Gemini |
| **Integraciones** | Google Calendar API v3 (`google-api-python-client`, `google-auth-oauthlib`, flujo OAuth2 offline) |
| **Despliegue Cloud** | Render (WSGI Gunicorn) + TiDB Cloud Serverless (TLS/SSL automático) |

---

## 📂 Estructura del Proyecto

```text
gestor-pepito-flask/
├── app/
│   ├── __init__.py           # Application Factory, registro de blueprints y filtro project_icon
│   ├── config.py             # Configuración, URI MySQL/TiDB con TLS y variables de entorno
│   ├── extensions.py         # Instancias de SQLAlchemy, Migrate y LoginManager
│   ├── models.py             # Modelos relacionales (User, Project, Task, Subtask, Chat...)
│   ├── seed.py               # Carga inicial idempotente (`flask seed`)
│   ├── blueprints/           # Controladores modulares: auth, dashboard, projects, tasks, chat, calendar_bp, settings
│   ├── services/             # Servicios externos: groq_service.py, google_calendar.py, gemini_service.py
│   ├── static/               # Hojas de estilo (5 temas CSS) y scripts JS
│   └── templates/            # Plantillas Jinja2 organizadas por módulo
├── Documentacion/
│   ├── MANUAL_DE_USUARIO.md  # Manual de usuario final
│   ├── INFORME_TECNICO.md    # Informe técnico de ingeniería de software
│   └── Capturas/             # Capturas de pantalla de la interfaz
├── migrations/               # Historial de migraciones Alembic / Flask-Migrate
├── .env.example              # Plantilla de variables de entorno
├── requirements.txt          # Dependencias de Python
├── run.py                    # Punto de entrada para desarrollo local
└── wsgi.py                   # Punto de entrada WSGI para producción (Gunicorn / Render)
```

---

## ⚙️ Instalación y Ejecución Local

### 1. Requisitos previos
- **Python 3.11** o superior.
- Servidor **MySQL 8.0+** local o base de datos en **TiDB Cloud Serverless**.
- *(Opcional)* Clave de API de [Groq Cloud](https://console.groq.com) para habilitar **Pepito IA**.
- *(Opcional)* Credenciales OAuth2 en [Google Cloud Console](https://console.cloud.google.com) para sincronizar **Google Calendar**.

### 2. Clonar e instalar dependencias

```bash
git clone https://github.com/fernandezcarlos91/gestor-pepito-flask.git
cd gestor-pepito-flask

python3 -m venv venv
source venv/bin/activate        # En Windows: venv\Scripts\activate

pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Configurar variables de entorno

Copia la plantilla `.env.example` y completa tus credenciales en `.env`:

```bash
cp .env.example .env
```

Variables principales en `.env`:

```ini
FLASK_APP=wsgi.py
FLASK_ENV=development
FLASK_DEBUG=1
SECRET_KEY=cambia-esta-clave-secreta-en-produccion

# Conexión MySQL local o TiDB Cloud Serverless
DATABASE_URL=mysql+pymysql://USUARIO:PASSWORD@localhost:3306/gestor_pepito

# Asistente Pepito IA (Groq Cloud)
GROQ_API_KEY=tu_api_key_de_groq
GROQ_MODEL=openai/gpt-oss-20b

# Sincronización Google Calendar (OAuth2)
GOOGLE_CLIENT_ID=tu_client_id
GOOGLE_CLIENT_SECRET=tu_client_secret
GOOGLE_REDIRECT_URI=http://127.0.0.1:5000/calendar/oauth/callback
```

### 4. Migrar la base de datos y cargar datos semilla

```bash
# Aplicar migraciones de esquema
flask db upgrade

# (Opcional) Cargar usuaria inicial y los 3 emprendimientos base
flask seed
```

> **Credenciales de demostración (`flask seed`):**
> - **Correo:** `marcia@gestorpepito.cl`
> - **Contraseña:** `marcia123`
>
> *Recomendación: cambia la contraseña desde **Ajustes** antes de utilizar la cuenta en producción.*

### 5. Ejecutar la aplicación

```bash
# Modo desarrollo
python run.py
```

Luego abre `http://127.0.0.1:5000` en tu navegador.

---

## ☁️ Despliegue en Producción (Render + TiDB Cloud)

La aplicación está preparada para ejecutarse con **Gunicorn** y gestionar automáticamente TLS/SSL al conectarse a bases de datos externas como **TiDB Cloud Serverless**:

- **Build Command:**
  ```bash
  pip install -r requirements.txt && flask db upgrade
  ```
- **Start Command:**
  ```bash
  gunicorn wsgi:app --workers 2 --threads 4 --timeout 120
  ```

> En **Google Cloud Console**, asegúrate de registrar el URI de redirección productivo `https://<tu-dominio>/calendar/oauth/callback` y reflejarlo en `GOOGLE_REDIRECT_URI`.

---

<div align="center">

**Gestor Pepito** · Proyecto Integrador A+S — **CFT Estatal de la Región del Maule**  
Desarrollado para potenciar la productividad de emprendedores locales.

</div>
