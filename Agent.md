# Agent.md — Especificación Técnica y Guía de Desarrollo de "Gestor Pepito"

## 1. Visión del Producto
**Gestor Pepito** es una plataforma web de organización y productividad diseñada a medida dentro del **Proyecto Integrador A+S (CFT Maule)** para la socia comunitaria **Marcia Guzmán**, quien lidera simultáneamente tres emprendimientos:
1. **El Rinconcito de Emiliano** (`#F59E0B`)
2. **Tierra de Bichos** (`#10B981`)
3. **Gigantos Juegos** (`#6366F1`)

El sistema busca centralizar tareas, subtareas, prioridades y plazos de sus múltiples negocios en un único panel visual e intuitivo, complementado con un asistente conversacional impulsado por Inteligencia Artificial (Google Gemini) y sincronización con Google Calendar para no perder fechas clave ni entregas.

---

## 2. Stack Tecnológico y Versiones Orientativas
- **Lenguaje base:** Python 3.11+
- **Framework Web:** Flask 3.0+
- **ORM y Base de Datos:** Flask-SQLAlchemy 3.1+ + PyMySQL / MySQL 8.0+ (`mysql+pymysql://USUARIO:PASSWORD@HOST:PUERTO/gestor_pepito`)
- **Migraciones:** Flask-Migrate 4.0+ (Alembic)
- **Autenticación y Sesiones:** Flask-Login 0.6+ y Werkzeug Security (`pbkdf2:sha256`)
- **Variables de Entorno:** python-dotenv 1.0+
- **Frontend / UI:** HTML5 (Jinja2), CSS3 con variables dinámicas de tema, Bootstrap 5.3+ (CDN + personalización local) y Bootstrap Icons
- **Inteligencia Artificial (fases posteriores):** Google Gemini API (`google-genai` / `google-generativeai`)
- **Agenda (fases posteriores):** Google Calendar API (`google-api-python-client`, `google-auth-oauthlib`)

*Restricción explícita de arquitectura:* No se utiliza Next.js, React, Supabase, Drizzle, TypeScript ni Tailwind CSS.

---

## 3. Módulos Funcionales
1. **Autenticación (`auth`):** Inicio de sesión (`/auth/login`), cierre de sesión (`/auth/logout`), registro inicial (`/auth/register`) y protección de rutas mediante `Flask-Login` (`@login_required`).
2. **Dashboard (`dashboard`):** Resumen ejecutivo con métricas reales de la base de datos (tareas pendientes, en progreso, urgentes/hoy, completadas), tarjetas de emprendimientos con conteo de pendientes y lista corta de próximas tareas prioritarias.
3. **Proyectos / Emprendimientos (`projects`):** CRUD de los emprendimientos de la socia (`/projects/`, `/projects/create`, `/projects/<id>/edit`, `/projects/<id>/delete`). **Regla de borrado seguro:** No se permite eliminar un proyecto si tiene tareas asociadas (`project.tasks.count() > 0`), evitando borrados en cascada accidentales.
4. **Tareas (`tasks`):** CRUD completo de tareas asociadas a cada emprendimiento (`/tasks/`, `/tasks/create`, `/tasks/<id>/edit`, `/tasks/<id>/status`, `/tasks/<id>/delete`), filtros por proyecto y estado, prioridades (`baja`, `media`, `alta`, `urgente`), estados (`pendiente`, `en_progreso`, `completada`) y fechas de vencimiento (`due_date`).
5. **Asistente IA (`chat`):** Historial de conversaciones y mensajería con el asistente "Pepito IA" (basado en Gemini) para organizar la semana, redactar ideas o priorizar pendientes.
6. **Calendario (`calendar_bp`):** Vista de compromisos y sincronización de tareas con fecha de vencimiento hacia Google Calendar.
7. **Ajustes y Personalización (`settings`):** Cambio de avatar de usuario, nombre completo, selección de tema visual de la aplicación y vinculación de cuenta Google.

---

## 4. Modelo de Datos (`app/models.py`)

### `User` (`users`)
- `id`: Integer, PK
- `email`: String(120), único, indexado, obligatorio
- `password_hash`: String(255), obligatorio (`pbkdf2:sha256`)
- `full_name`: String(120), obligatorio
- `avatar_url`: Text / LONGTEXT, opcional (Data URI Base64 persistente en BD o URL)
- `theme`: String(50), default `'default'`
- `google_refresh_token`: Text, opcional
- `created_at` / `updated_at`: DateTime (UTC)

### `Project` (`projects`)
- `id`: Integer, PK
- `name`: String(120), obligatorio
- `slug`: String(120), único, indexado, obligatorio
- `color`: String(7), formato hexadecimal (ej. `#F59E0B`), default `'#6366F1'`
- `icon`: String(50), identificador de ícono (ej. `UtensilsCrossed`, `Sprout`, `PartyPopper`), default `'bi-briefcase'`
- `description`: Text, opcional
- `user_id`: Integer, FK opcional a `users.id` (permite proyectos globales o por usuario)
- `created_at` / `updated_at`: DateTime (UTC)

### `Task` (`tasks`)
- `id`: Integer, PK
- `project_id`: Integer, FK a `projects.id`, obligatorio
- `user_id`: Integer, FK a `users.id`, obligatorio
- `title`: String(200), obligatorio
- `description`: Text, opcional
- `priority`: String(20), valores: `'baja'`, `'media'`, `'alta'`, `'urgente'` (default `'media'`)
- `status`: String(20), valores: `'pendiente'`, `'en_progreso'`, `'completada'` (default `'pendiente'`)
- `due_date`: DateTime, opcional
- `google_event_id`: String(255), opcional
- `sync_pending`: Boolean, default `False`
- `created_at` / `updated_at`: DateTime (UTC)

### `Subtask` (`subtasks`)
- `id`: Integer, PK
- `task_id`: Integer, FK a `tasks.id`, obligatorio
- `title`: String(200), obligatorio
- `is_completed`: Boolean, default `False`
- `sort_order`: Integer, default `0`
- `created_at` / `updated_at`: DateTime (UTC)

### `ChatConversation` (`chat_conversations`)
- `id`: Integer, PK
- `user_id`: Integer, FK a `users.id`, obligatorio
- `title`: String(200), default `'Nueva conversación'`
- `created_at` / `updated_at`: DateTime (UTC)

### `ChatMessage` (`chat_messages`)
- `id`: Integer, PK
- `conversation_id`: Integer, FK a `chat_conversations.id`, obligatorio
- `sender`: String(20), valores: `'user'`, `'assistant'`, `'system'`
- `content`: Text, obligatorio
- `created_at`: DateTime (UTC)

---

## 5. Personalización
- **Avatar de usuario:** El usuario puede subir una imagen o actualizar la URL de su avatar desde la sección de Ajustes; se muestra de forma destacada en la barra lateral (o iniciales si no tiene imagen).
- **Temas de color (Paletas de la App):** El usuario puede elegir entre al menos 5 temas visuales inyectados mediante el atributo `data-theme` en el contenedor raíz:
  - `default`: Azul índigo corporativo y sidebar oscura clásica.
  - `ocean`: Tonos azul marino y cian refrescante.
  - `forest`: Tonos verde bosque y esmeralda natural.
  - `sunset`: Tonos cálidos terracota, ámbar y coral.
  - `emprendedora`: Paleta violeta/magenta vibrante pensada para energía creativa.
- **Colores e Íconos por Emprendimiento:** Cada proyecto cuenta con su propio color hexadecimal e ícono seleccionable desde una grilla visual de 24 íconos de **Bootstrap Icons** (`bi-*`), utilizado en etiquetas (badges), bordes de tarjetas e indicadores visuales. El filtro Jinja `project_icon` (`resolve_project_icon`) mapea automáticamente los identificadores del seed inicial (`UtensilsCrossed` → `bi-cup-hot-fill`, `Sprout` → `bi-flower1`, `PartyPopper` → `bi-balloon-fill`).
- **Seed Inicial de Marcia Guzmán (`flask seed` / `app/seed.py`):**
  - **Usuaria:** Marcia Guzmán (`marcia@gestorpepito.cl` / `marcia123` / `theme: emprendedora`)
  - **Proyectos:**
    1. **El Rinconcito de Emiliano** — Slug: `el-rinconcito-de-emiliano` — Color: `#F59E0B` — Icon: `UtensilsCrossed` (`bi-cup-hot-fill`)
    2. **Tierra de Bichos** — Slug: `tierra-de-bichos` — Color: `#10B981` — Icon: `Sprout` (`bi-flower1`)
    3. **Gigantos Juegos** — Slug: `gigantos-juegos` — Color: `#6366F1` — Icon: `PartyPopper` (`bi-balloon-fill`)

---

## 6. Principios de UI (Desktop + Móvil)
- **Desktop:** Barra lateral izquierda fija y oscura (`sidebar`) que presenta el avatar de la usuaria, su nombre completo, el menú de navegación principal (*Dashboard, Tareas, Proyectos, Asistente, Calendario, Ajustes*) y el botón para cerrar sesión.
- **Área Principal:** Fondo suave de alto contraste, tarjetas (`cards`) con bordes redondeados (`border-radius: 1rem`), sombras sutiles y visualización clara de los emprendimientos.
- **Móvil:** Diseño 100% adaptable mediante el componente `offcanvas` de Bootstrap 5, permitiendo abrir y cerrar el menú lateral cómodamente desde una barra superior compacta en pantallas pequeñas.

---

## 7. Estructura de Carpetas
```text
gestor-pepito-flask/
├── Agent.md
├── requirements.txt
├── .env.example
├── .gitignore
├── run.py
├── migrations/
│   ├── alembic.ini
│   ├── env.py
│   ├── README
│   ├── script.py.mako
│   └── versions/
│       └── 0001_inicial.py
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── extensions.py
│   ├── models.py
│   ├── seed.py
│   ├── blueprints/
│   │   ├── __init__.py
│   │   ├── auth.py
│   │   ├── dashboard.py
│   │   ├── projects.py
│   │   ├── tasks.py
│   │   ├── chat.py
│   │   ├── calendar_bp.py
│   │   └── settings.py
│   ├── services/
│   │   ├── __init__.py
│   │   ├── gemini_service.py
│   │   └── google_calendar.py
│   ├── templates/
│   │   ├── base.html
│   │   ├── auth/
│   │   │   ├── login.html
│   │   │   └── register.html
│   │   ├── dashboard/
│   │   │   └── index.html
│   │   ├── projects/
│   │   │   ├── index.html
│   │   │   └── form.html
│   │   └── tasks/
│   │       ├── index.html
│   │       └── form.html
│   └── static/
│       ├── css/
│       │   └── style.css
│       └── js/
│           └── app.js
```

---

## 8. Convenciones de Código
- **Idioma de comentarios y docstrings:** Todo comentario en el código, docstrings y mensajes hacia el usuario deben estar íntegramente en **español**.
- **Nombres de identificadores:** Clases en `PascalCase`, funciones, métodos y variables en `snake_case`, constantes en `UPPER_SNAKE_CASE`.
- **Arquitectura modular:** Cada dominio funcional reside en su propio Blueprint dentro de `app/blueprints/` y delega la lógica externa en `app/services/`.
- **Patrón Application Factory:** Inicialización limpia en `create_app()` dentro de `app/__init__.py`.

---

## 9. Orden de Implementación por Fases
- **Fase 1 (Completada):** Definición de `Agent.md`, estructura base del proyecto Flask, configuración, extensiones, modelos SQLAlchemy completos, blueprints esqueleto y layout base responsive (`base.html` + `style.css`).
- **Fase 2 (Completada):** Configuración de URI MySQL (`gestor_pepito`), migración inicial lista con `Flask-Migrate` (`migrations/`), comando `flask seed` idempotente (usuaria Marcia + 3 emprendimientos), autenticación completa (`auth`) y dashboard mínimo protegido con `@login_required`.
- **Fase 3 (Completada):** CRUD completo de Proyectos (`projects`) con protección contra borrado si existen tareas, CRUD completo de Tareas (`tasks`) con filtros y cambio rápido de estado, y métricas operativas reales en `dashboard`.
- **Fase 4:** Módulo de Ajustes (`settings`) con cambio de tema visual, edición de perfil y subida de avatar, además de gestión de subtareas.
- **Fase 5:** Integración del Asistente IA con Google Gemini (`gemini_service.py` y blueprint `chat`).
- **Fase 6:** Integración bidireccional o de exportación con Google Calendar API (`google_calendar.py` y `calendar_bp`).
