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
- **ORM y Base de Datos:** Flask-SQLAlchemy 3.1+ + PyMySQL / MySQL 8.0+
- **Migraciones:** Flask-Migrate 4.0+ (Alembic)
- **Autenticación y Sesiones:** Flask-Login 0.6+ y Werkzeug Security
- **Variables de Entorno:** python-dotenv 1.0+
- **Frontend / UI:** HTML5 (Jinja2), CSS3 con variables dinámicas de tema, Bootstrap 5.3+ (CDN + personalización local) y Bootstrap Icons
- **Inteligencia Artificial (fases posteriores):** Google Gemini API (`google-genai` / `google-generativeai`)
- **Agenda (fases posteriores):** Google Calendar API (`google-api-python-client`, `google-auth-oauthlib`)

*Restricción explícita de arquitectura:* No se utiliza Next.js, React, Supabase, Drizzle, TypeScript ni Tailwind CSS.

---

## 3. Módulos Funcionales
1. **Autenticación (`auth`):** Inicio de sesión, cierre de sesión, registro inicial y protección de rutas mediante `Flask-Login`.
2. **Dashboard (`dashboard`):** Resumen ejecutivo con métricas superiores (tareas pendientes, urgentes, completadas hoy), filtro rápido por emprendimiento y vista general del día.
3. **Proyectos / Emprendimientos (`projects`):** Gestión de los emprendimientos de la socia (crear, editar nombre, descripción, ícono y color identificatorio en formato hexadecimal).
4. **Tareas y Subtareas (`tasks`):** CRUD completo de tareas asociadas a cada emprendimiento, niveles de prioridad (`baja`, `media`, `alta`, `urgente`), estados (`pendiente`, `en_progreso`, `completada`), fechas de vencimiento y lista de subtareas ordenables (`Subtask`).
5. **Asistente IA (`chat`):** Historial de conversaciones y mensajería con el asistente "Pepito IA" (basado en Gemini) para organizar la semana, redactar ideas o priorizar pendientes.
6. **Calendario (`calendar_bp`):** Vista de compromisos y sincronización de tareas con fecha de vencimiento hacia Google Calendar.
7. **Ajustes y Personalización (`settings`):** Cambio de avatar de usuario, nombre completo, selección de tema visual de la aplicación y vinculación de cuenta Google.

---

## 4. Modelo de Datos (`app/models.py`)

### `User` (`users`)
- `id`: Integer, PK
- `email`: String(120), único, indexado, obligatorio
- `password_hash`: String(255), obligatorio
- `full_name`: String(120), obligatorio
- `avatar_url`: String(255), opcional
- `theme`: String(50), default `'default'`
- `google_refresh_token`: Text, opcional
- `created_at` / `updated_at`: DateTime (UTC)

### `Project` (`projects`)
- `id`: Integer, PK
- `name`: String(120), obligatorio
- `slug`: String(120), único, indexado, obligatorio
- `color`: String(7), formato hexadecimal (ej. `#F59E0B`), default `'#6366F1'`
- `icon`: String(50), ícono de Bootstrap Icons, default `'bi-briefcase'`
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
- **Avatar de usuario:** El usuario puede subir una imagen o actualizar la URL de su avatar desde la sección de Ajustes; se muestra de forma destacada en la barra lateral.
- **Temas de color (Paletas de la App):** El usuario puede elegir entre al menos 5 temas visuales inyectados mediante el atributo `data-theme` en el contenedor raíz:
  - `default`: Azul índigo corporativo y sidebar oscura clásica.
  - `ocean`: Tonos azul marino y cian refrescante.
  - `forest`: Tonos verde bosque y esmeralda natural.
  - `sunset`: Tonos cálidos terracota, ámbar y coral.
  - `emprendedora`: Paleta violeta/magenta vibrante pensada para energía creativa.
- **Colores por Emprendimiento:** Cada proyecto cuenta con su propio color hexadecimal configurable al crear o editar, utilizado en etiquetas (badges), bordes de tarjetas e indicadores visuales.
- **Seed Inicial de Marcia Guzmán:**
  1. **El Rinconcito de Emiliano** — Color: `#F59E0B` (Ámbar)
  2. **Tierra de Bichos** — Color: `#10B981` (Esmeralda)
  3. **Gigantos Juegos** — Color: `#6366F1` (Índigo)

---

## 6. Principios de UI (Desktop + Móvil)
- **Desktop:** Barra lateral izquierda fija y oscura (`sidebar`) que presenta el avatar de la usuaria, su nombre completo, rol/socia y el menú de navegación principal (*Dashboard, Tareas, Proyectos, Asistente, Calendario, Ajustes*).
- **Área Principal:** Fondo suave de alto contraste, tarjetas (`cards`) con bordes redondeados (`border-radius: 1rem`), sombras sutiles y fila superior de métricas clave.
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
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── extensions.py
│   ├── models.py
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
│   │   └── base.html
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
- **Fase 1 (Actual):** Definición de `Agent.md`, estructura base del proyecto Flask, configuración, extensiones, modelos SQLAlchemy completos, blueprints esqueleto y layout base responsive (`base.html` + `style.css`).
- **Fase 2:** Conexión real a MySQL, migraciones con `Flask-Migrate`, comando/script de *seed* inicial (usuaria Marcia + 3 emprendimientos) y autenticación completa (`auth`).
- **Fase 3:** CRUD de Proyectos (`projects`), Tareas y Subtareas (`tasks`) y métricas reales en `dashboard`.
- **Fase 4:** Módulo de Ajustes (`settings`) con cambio de tema visual, edición de perfil y subida de avatar.
- **Fase 5:** Integración del Asistente IA con Google Gemini (`gemini_service.py` y blueprint `chat`).
- **Fase 6:** Integración bidireccional o de exportación con Google Calendar API (`google_calendar.py` y `calendar_bp`).

---

## 10. Fuera de Alcance de la Fase 1
- Conexión activa y creación física de tablas en un servidor MySQL en ejecución.
- Lógica funcional del chatbot con la API de Google Gemini.
- Flujo OAuth2 y sincronización real con Google Calendar API.
- Pantallas secundarias detalladas de CRUD (se implementan a partir de la Fase 2 y 3 sobre `base.html`).
