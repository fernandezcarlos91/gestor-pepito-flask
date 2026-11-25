# BASE DE CONOCIMIENTO MAESTRA DEL PROYECTO (PROJECT KNOWLEDGE BASE)
# SISTEMA "GESTOR PEPITO"

---

## 0. ÍNDICE GENERAL

1. [Resumen Ejecutivo](#1-resumen-ejecutivo)
   - 1.1 Resumen en una frase
   - 1.2 Resumen en un párrafo
   - 1.3 Resumen ejecutivo extendido (una página)
2. [Contexto, Propósito y Dominio](#2-contexto-propósito-y-dominio)
   - 2.1 Origen del proyecto y vinculación comunitaria (A+S CFT Maule)
   - 2.2 La socia comunitaria y sus emprendimientos
   - 2.3 Problemas detectados y objetivos centrales
   - 2.4 Tipos de usuarios y casos de uso principales
   - 2.5 Identificación, versión y estado de madurez
3. [Stack Tecnológico Detallado](#3-stack-tecnológico-detallado)
   - 3.1 Backend y framework principal
   - 3.2 Persistencia de datos y base de datos
   - 3.3 Autenticación y seguridad
   - 3.4 Inteligencia Artificial y servicios externos
   - 3.5 Frontend, diseño y experiencia de usuario
   - 3.6 Tabla de dependencias y versiones de producción
4. [Estructura del Proyecto y Organización de Archivos](#4-estructura-del-proyecto-y-organización-de-archivos)
   - 4.1 Árbol de directorios completo comentado
   - 4.2 Responsabilidad detallada por módulo y archivo
5. [Arquitectura del Sistema](#5-arquitectura-del-sistema)
   - 5.1 Patrón arquitectónico general (Application Factory + Blueprints + Services)
   - 5.2 Capas del software y responsabilidades
   - 5.3 Diagrama de arquitectura del sistema (Mermaid)
   - 5.4 Diagrama de componentes de software (Mermaid)
   - 5.5 Flujo de datos de extremo a extremo
   - 5.6 Diagramas de secuencia de flujos críticos (Mermaid)
6. [Módulos y Componentes del Sistema](#6-módulos-y-componentes-del-sistema)
   - 6.1 Núcleo de la aplicación (`app/__init__.py`, `config.py`, `extensions.py`)
   - 6.2 Módulo de Autenticación (`app/blueprints/auth.py`)
   - 6.3 Módulo de Panel de Control (`app/blueprints/dashboard.py`)
   - 6.4 Módulo de Emprendimientos y Proyectos (`app/blueprints/projects.py`)
   - 6.5 Módulo de Tareas y Subtareas (`app/blueprints/tasks.py`)
   - 6.6 Módulo de Asistente Conversacional IA (`app/blueprints/chat.py`)
   - 6.7 Módulo de Calendario y Agenda (`app/blueprints/calendar_bp.py`)
   - 6.8 Módulo de Ajustes y Personalización (`app/blueprints/settings.py`)
   - 6.9 Servicio de IA Groq (`app/services/groq_service.py`)
   - 6.10 Servicio de Google Calendar (`app/services/google_calendar.py`)
   - 6.11 Servicio legado Google Gemini (`app/services/gemini_service.py`)
   - 6.12 Módulo de inicialización de datos semilla (`app/seed.py`)
7. [Catálogo Exhaustivo de Funcionalidades](#7-catálogo-exhaustivo-de-funcionalidades)
8. [Flujos de Usuario Paso a Paso](#8-flujos-de-usuario-paso-a-paso)
   - 8.1 Flujo de inicio de sesión y recuperación de entorno
   - 8.2 Flujo de gestión de emprendimientos (alta, edición, protección contra borrado)
   - 8.3 Flujo de gestión de tareas con subtareas dinámicas
   - 8.4 Flujo interactivo con el asistente "Pepito IA" y creación conversacional
   - 8.5 Flujo de visualización de calendario y sincronización con Google Calendar
   - 8.6 Flujo de personalización visual (temas de color y avatar)
9. [Interfaz de Usuario y Pantallas](#9-interfaz-de-usuario-y-pantallas)
   - 9.1 Layout base y navegación (Desktop y Mobile Offcanvas)
   - 9.2 Pantalla de Inicio de Sesión (`/auth/login`)
   - 9.3 Pantalla de Registro (`/auth/register`)
   - 9.4 Pantalla de Dashboard (`/`)
   - 9.5 Pantalla de Mis Emprendimientos (`/projects/`)
   - 9.6 Pantalla de Formulario de Emprendimiento (`/projects/create`, `/projects/<id>/edit`)
   - 9.7 Pantalla de Gestión de Tareas (`/tasks/`)
   - 9.8 Pantalla de Formulario de Tarea y Checklist (`/tasks/create`, `/tasks/<id>/edit`)
   - 9.9 Pantalla del Asistente Pepito IA (`/chat/`)
   - 9.10 Pantalla de Calendario y Agenda (`/calendar/`)
   - 9.11 Pantalla de Ajustes y Personalización (`/settings/`)
10. [Modelo de Datos y Base de Datos](#10-modelo-de-datos-y-base-de-datos)
    - 10.1 Diccionario de datos de tablas y campos
    - 10.2 Relaciones, restricciones de clave foránea y borrado seguro
    - 10.3 Diagrama Entidad-Relación (Mermaid)
    - 10.4 Migraciones con Flask-Migrate (Alembic)
    - 10.5 Datos semilla iniciales (`flask seed`)
11. [Catálogo de API y Endpoints HTTP](#11-catálogo-de-api-y-endpoints-http)
12. [Lógica de Negocio y Reglas Operativas](#12-lógica-de-negocio-y-reglas-operativas)
13. [Autenticación, Autorización y Seguridad](#13-autenticación-autorización-y-seguridad)
14. [Integraciones Externas](#14-integraciones-externas)
    - 14.1 Groq Cloud API (Asistente Pepito IA)
    - 14.2 Google Calendar API v3 (OAuth2 & Sincronización)
    - 14.3 Google Gemini Generative Language API (Legado/Alternativo)
15. [Configuración y Variables de Entorno](#15-configuración-y-variables-de-entorno)
16. [Instalación, Ejecución y Despliegue](#16-instalación-ejecución-y-despliegue)
17. [Dependencias del Proyecto](#17-dependencias-del-proyecto)
18. [Estrategia de Pruebas y Calidad de Software](#18-estrategia-de-pruebas-y-calidad-de-software)
19. [Manejo de Errores, Logs y Observabilidad](#19-manejo-de-errores-logs-y-observabilidad)
20. [Rendimiento, Optimización y Escalabilidad](#20-rendimiento-optimización-y-escalabilidad)
21. [Estado Actual del Proyecto y Deuda Técnica](#21-estado-actual-del-proyecto-y-deuda-técnica)
22. [Material para Presentaciones (Pitch, Defensa y Demo)](#22-material-para-presentaciones-pitch-defensa-y-demo)
23. [Material para el Manual de Usuario](#23-material-para-el-manual-de-usuario)
24. [Glosario del Proyecto](#24-glosario-del-proyecto)
25. [Información Faltante y Preguntas Abiertas](#25-información-faltante-y-preguntas-abiertas)
26. [Apéndices y Referencias Rápidas](#26-apéndices-y-referencias-rápidas)
    - 26.1 Catálogo completo de íconos de emprendimientos
    - 26.2 Especificación técnica de los 5 temas visuales
    - 26.3 Fragmentos de código representativos
- [Checklist de Cobertura Documental](#checklist-de-cobertura-documental)

---

## 1. RESUMEN EJECUTIVO

### 1.1 Resumen en una frase
**Gestor Pepito** es una plataforma web modular en Python/Flask diseñada para centralizar, priorizar y gestionar las tareas operativas de múltiples emprendimientos simultáneos, integrando un asistente inteligente con IA (Groq) con capacidad de ejecutar acciones en base de datos y sincronización de agenda con Google Calendar.

### 1.2 Resumen en un párrafo
Desarrollada bajo el marco del Proyecto Integrador Aprendizaje más Servicio (A+S) del CFT Maule para la emprendedora Marcia Guzmán, **Gestor Pepito** resuelve la dispersión de compromisos generada por liderar concurrentemente tres negocios de diferente naturaleza: *El Rinconcito de Emiliano* (gastronomía), *Tierra de Bichos* (biodiversidad y plantas) y *Gigantos Juegos* (eventos y arriendo de juegos). La plataforma ofrece un panel de control con métricas en tiempo real, gestión completa de tareas con checklists dinámicos de subtareas, categorización por colores e íconos personalizados, agenda mensual interactiva con sincronización bidireccional hacia Google Calendar, personalización visual con 5 temas y el asistente conversacional *Pepito IA*, capaz de responder consultas contextualizadas y crear tareas automáticamente mediante lenguaje natural.

### 1.3 Resumen ejecutivo extendido (una página)
En el ecosistema del microemprendimiento chileno, es común que una misma persona lidere dos o más iniciativas económicas concurrentes para diversificar sus ingresos. En este contexto, **Marcia Guzmán**, socia comunitaria vinculada al Centro de Formación Técnica San Agustín (CFT Maule), gestiona tres actividades comerciales simultáneas con plazos, insumos, clientes y fechas de entrega independientes. La ausencia de una herramienta centralizada genera dispersión de información, sobrecarga cognitiva y riesgo de incumplimiento en fechas críticas.

**Gestor Pepito** es una aplicación web integral construida bajo una estricta arquitectura Python/Flask, sin frameworks JavaScript pesados, priorizando la ligereza, la compatibilidad móvil completa y la usabilidad directa. El sistema se estructura en torno a las siguientes capacidades operativas:

1. **Gestión Multinegocio:** Administración visual de proyectos con asignación de código de color hexadecimal (ej. `#F59E0B`, `#10B981`, `#6366F1`) e íconos identificatorios (catálogo de 24 íconos Bootstrap Icons con mapeo retrocompatible). Incorpora una regla de borrado seguro que previene la eliminación accidental de un emprendimiento si existen tareas vinculadas.
2. **Tareas y Checklists Operativos:** Registro de tareas con fecha límite, niveles de prioridad (*baja, media, alta, urgente*) y estados operativos (*pendiente, en progreso, completada*). Cada tarea admite una lista dinámica de subtareas ordenadas que pueden marcarse en tiempo real vía AJAX sin recargar la página, actualizando barras de progreso y porcentajes en vivo.
3. **Asistente Inteligente Conversacional (Pepito IA):** Motor impulsado por la API de Groq Cloud (modelos de lenguaje de alta velocidad de inferencia; por defecto `openai/gpt-oss-20b` con fallbacks a `openai/gpt-oss-120b` y `qwen/qwen3.8-27b`, definidos literalmente en `app/services/groq_service.py`). El asistente inyecta el contexto vivo de la usuaria (emprendimientos, conteos de pendientes, próximas tareas a vencer) y posee capacidades de ejecución controlada: cuando el usuario le instruye crear una tarea en lenguaje natural, el modelo genera un bloque estructurado `task_action` que el backend valida, persiste en MySQL y sincroniza en la agenda.
4. **Agenda y Sincronización con Google Calendar:** Cuadrícula de calendario mensual con navegación temporal, filtrado dinámico por emprendimiento mediante botones tipo píldora, listado cronológico mensual y conexión OAuth2 mediante protocolo offline que permite canjear un `refresh_token` persistente. Las tareas con fecha límite pueden sincronizarse de manera manual o automática, guardando el identificador del evento de Google (`google_event_id`).
5. **Personalización y Accesibilidad Visual:** Selección entre 5 temas cromáticos completos (*Corporativo Default, Océano, Bosque, Atardecer y Emprendedora*) persistidos a nivel de usuario e inyectados vía atributo CSS `data-theme`, garantizando alto contraste en barras laterales y componentes. Admite además la subida y procesamiento local de foto de perfil (PNG, JPG, WEBP de hasta 2 MB) o el renderizado automático de iniciales.

El software cumple con altos estándares de ingeniería: arquitectura desacoplada mediante Application Factory y Blueprints, base de datos relacional MySQL normalizada con migraciones versionadas por Alembic, sanitización de credenciales en logs y diseño responsivo adaptable tanto a pantallas de escritorio como a teléfonos móviles mediante el componente *Offcanvas* de Bootstrap 5.

---

## 2. CONTEXTO, PROPÓSITO Y DOMINIO

### 2.1 Origen del proyecto y vinculación comunitaria (A+S CFT Maule)
El proyecto nace como parte del **Proyecto Integrador de Aprendizaje más Servicio (A+S)** de la carrera de Técnico en Computación e Informática del **CFT Maule** (Región del Maule, Chile). La metodología A+S combina el aprendizaje académico con el servicio directo a socios comunitarios reales de la región, desarrollando soluciones tecnológicas de impacto tangible.
*(Respaldo: `Agent.md` líneas 3-9, `app/templates/base.html` línea 37)*.

### 2.2 La socia comunitaria y sus emprendimientos
La socia comunitaria para quien se diseñó la solución es **Marcia Guzmán** (`marcia@gestorpepito.cl`), microempresaria maulina que opera tres emprendimientos simultáneos:
1. **El Rinconcito de Emiliano:** Rubro gastronómico, banquetes y repostería casera.
   - Slug: `el-rinconcito-de-emiliano`
   - Color oficial: `#F59E0B` (Ámbar / Naranja dorado)
   - Ícono representativo: `bi-cup-hot-fill` (Café/Gastronomía, alias original `UtensilsCrossed`)
2. **Tierra de Bichos:** Rubro ambiental, venta y cuidado de plantas, suculentas, terrarios, biodiversidad y naturaleza.
   - Slug: `tierra-de-bichos`
   - Color oficial: `#10B981` (Verde esmeralda)
   - Ícono representativo: `bi-flower1` (Plantas/Flores, alias original `Sprout`)
3. **Gigantos Juegos:** Rubro de entretenimiento infantil, arriendo y mantención de juegos inflables y organización de eventos familiares.
   - Slug: `gigantos-juegos`
   - Color oficial: `#6366F1` (Azul índigo / Violeta)
   - Ícono representativo: `bi-balloon-fill` (Globos/Fiesta, alias original `PartyPopper`)
*(Respaldo: `Agent.md` líneas 4-7, 106-112; `app/seed.py` líneas 18-40; `app/blueprints/projects.py` líneas 20-25)*.

### 2.3 Problemas detectados y objetivos centrales
- **Problema 1: Sobrecarga cognitiva y fragmentación.** Marcia administraba pedidos, insumos y eventos en libretas, chats de WhatsApp independientes y notas sueltas, lo que causaba olvido de compromisos y retrasos.
- **Problema 2: Falta de visibilidad de prioridades.** Dificultad para saber con certeza qué tarea era urgente en el día entre los 3 negocios.
- **Problema 3: Desfase entre planificación y agenda móvil.** Las fechas acordadas en conversaciones no se reflejaban de inmediato en el calendario del teléfono inteligente (Google Calendar).
- **Objetivos del sistema:**
  - Unificar la gestión de tareas de los tres negocios bajo una sola interfaz web limpia y sin distracciones.
  - Proveer métricas operativas directas (pendientes, en curso, urgentes y completadas).
  - Dotar a la usuaria de un asistente conversacional capaz de recordarle qué tiene pendiente y transcribir notas orales/escritas a tareas estructuradas.
  - Sincronizar fechas de entrega con Google Calendar sin intervención manual compleja.

### 2.4 Tipos de usuarios y casos de uso principales
- **Socia Microempresaria (Rol Único Actual / Marcia Guzmán):**
  - Consulta el Dashboard al inicio de la jornada para ver qué vence hoy.
  - Crea tareas con fecha y hora asociadas a un negocio concreto.
  - Desglosa tareas complejas en subtareas y las va marcando a medida que avanza en el taller o la cocina.
  - Abre el Asistente IA para preguntar: *"¿Qué tengo pendiente en El Rinconcito de Emiliano?"* o *"Crea una tarea urgente para comprar harina y globos mañana a las 10:00"*.
  - Revisa la vista de calendario mensual filtrando por color de negocio.
  - Sincroniza las tareas hacia el calendario de Google en su dispositivo móvil.
- **Administrador de Sistema / Desarrollador (vía CLI):**
  - Aplica migraciones de esquema con `flask db upgrade`.
  - Puebla o restablece la cuenta de Marcia y los tres proyectos base con `flask seed`.

### 2.5 Identificación, versión y estado de madurez
- **Nombre oficial del software:** Gestor Pepito
- **Repositorio de código:** `gestor-pepito-flask`
- **Versión del código:** 1.0.0 (Fases 1 a 6 de `Agent.md` implementadas en el código base activo, más Fase 7 de despliegue cloud en producción).
- **Estado de madurez:** **Desplegado y operativo en entorno productivo cloud (`https://gestor-pepito.onrender.com`)**. La plataforma se encuentra en funcionamiento continuo bajo arquitectura PaaS (Render en región Virginia `us-east`) con persistencia serverless resiliente en TiDB Cloud (AWS `us-east-1`), autenticación OAuth2 de Google en producción y asistente inteligente impulsado por Groq Cloud.

---

## 3. STACK TECNOLÓGICO DETALLADO

### 3.1 Backend y framework principal
- **Python 3.9+ / Python 3.11+:** Lenguaje base. El proyecto fue adaptado para máxima compatibilidad con Python 3.9 (entornos Debian/Ubuntu antiguos y macOS) y Python 3.11+. *(Respaldo: `requirements.txt`, git log commit `b321223`)*.
- **Flask (v3.0.3):** Framework web WSGI ligero basado en Werkzeug y Jinja2. Utilizado con el patrón de fábrica `create_app()`.
- **Werkzeug (v3.0.4):** Servidor WSGI subyacente, utilidades de seguridad criptográfica para contraseñas (`generate_password_hash` con método `pbkdf2:sha256`), y sanitización de archivos (`secure_filename`).
- **Jinja2 (integrado en Flask 3.0.3):** Motor de plantillas HTML del lado del servidor, con filtros personalizados como `project_icon`.

### 3.2 Persistencia de datos y base de datos
- **TiDB Cloud Serverless / MySQL 8.0+ / MariaDB 10.4+:** Motor de base de datos relacional compatible con el estándar MySQL 8.0. En el entorno productivo de producción, opera sobre un clúster de **TiDB Cloud Serverless** alojado en AWS región **`us-east-1`** (N. Virginia), escuchando en el puerto `4000` con la base de datos `gestor_pepito`. Dicho entorno exige obligatoriamente cifrado en tránsito **TLS 1.2+**, implementado a través de la función `build_engine_options()` en `app/config.py` mediante `ssl.create_default_context()`, lo que permite validar los certificados CA del sistema operativo sin requerir archivos `.pem` locales adicionales.
- **Flask-SQLAlchemy (v3.1.1):** Extensión ORM que mapea modelos Python a tablas MySQL / TiDB. Configurado con `pool_recycle = 280` y `pool_pre_ping = True` para evitar desconexiones ante caídas o tiempos de inactividad de conexiones remotas.
- **PyMySQL (v1.1.1):** Conector nativo de Python puro para comunicarse con el servidor MySQL/TiDB mediante sockets TCP (`mysql+pymysql://...`).
- **cryptography (v43.0.1):** Requerido por PyMySQL para autenticación segura en MySQL 8.0 (`caching_sha2_password`).
- **Flask-Migrate (v4.0.7) & Alembic:** Sistema de control de versiones y migraciones de esquema sobre la base de datos (revisiones `0001_inicial.py` y `0002_avatar_data_url.py`).

### 3.3 Autenticación y seguridad
- **Flask-Login (v0.6.3):** Gestión de sesiones de usuario autenticado mediante cookies de sesión firmadas, control de acceso mediante el decorador `@login_required` y callback `user_loader`.
- **python-dotenv (v1.0.1):** Carga automática de variables de entorno desde el archivo `.env`.

### 3.4 Inteligencia Artificial y servicios externos
- **Groq Python SDK (`groq >= 0.11.0`):** SDK oficial para consultar la API de inferencia de ultrabaja latencia de Groq Cloud (proveedor primario del Asistente Pepito IA).
- **Google Generative AI (`google-generativeai==0.8.3`):** SDK de Google Gemini (módulo de servicio alternativo/legado).
- **Google API Client (`google-api-python-client==2.149.0`):** Cliente oficial de Google para invocar la API REST de Google Calendar v3.
- **Google Auth OAuthlib (`google-auth-oauthlib==1.2.1` & `google-auth-httplib2==0.2.0`):** Manejo del flujo de consentimiento OAuth2, generación de URL de autorización e intercambio de código por tokens con alcance offline.
- **Certifi:** Gestión de certificados SSL para llamadas HTTPS hacia endpoints externos.

### 3.5 Frontend, diseño y experiencia de usuario
- **HTML5 semántico** con plantillas Jinja2 renderizadas del lado del servidor (SSR).
- **Bootstrap 5.3.3 (CDN oficial):** Framework de interfaz de usuario para el sistema de grillas responsivo, tarjetas (`cards`), modales interactivos y menú lateral tipo `offcanvas` en dispositivos móviles.
- **Bootstrap Icons 1.11.3 (CDN oficial):** Colección de íconos vectoriales SVG/webfonts utilizados en toda la aplicación (`bi-*`).
- **CSS3 personalizado (`app/static/css/style.css`):** Variables dinámicas (`--sidebar-bg`, `--sidebar-accent`, etc.) para los 5 temas visuales, animaciones de entrada, estilos para el selector de íconos, componentes de chat y calendario mensual.
- **JavaScript nativo vainilla (`app/static/js/app.js`):** Sin frameworks SPA pesados (cumpliendo con la directriz de `Agent.md` que prohíbe React, Next.js o Tailwind). Manejo de DOM para:
  - Checklists dinámicos de subtareas en formularios (agregar, subir, bajar, eliminar).
  - Peticiones asíncronas `fetch()` (AJAX) para alternar el estado de subtareas con degradación elegante a formularios tradicionales.
  - Sincronización en vivo del tema visual.
  - Desplazamiento automático del área de mensajes del chat y chips de sugerencias interactivas.
  - Reubicación de modales en `document.body` para evitar problemas de contexto de apilamiento CSS (*stacking context*).

### 3.6 Tabla de dependencias y versiones de producción

| Paquete | Versión Exacta | Propósito en el Proyecto | Archivo de Origen |
| :--- | :--- | :--- | :--- |
| `Flask` | `3.0.3` | Núcleo web, enrutamiento, contextos y servidor WSGI | `requirements.txt` |
| `Flask-SQLAlchemy` | `3.1.1` | Mapeo objeto-relacional (ORM) para modelos de BD | `requirements.txt` |
| `Flask-Login` | `0.6.3` | Manejo de sesiones de usuario y protección de rutas | `requirements.txt` |
| `Flask-Migrate` | `4.0.7` | Integración de Alembic para migraciones de esquema | `requirements.txt` |
| `Werkzeug` | `3.0.4` | Criptografía de contraseñas y utilidades WSGI | `requirements.txt` |
| `gunicorn` | `22.0.0` | Servidor HTTP WSGI para producción (Render / VPS) | `requirements.txt` |
| `PyMySQL` | `1.1.1` | Conector nativo de Python para servidor MySQL | `requirements.txt` |
| `cryptography` | `43.0.1` | Soporte criptográfico para contraseñas de MySQL 8 | `requirements.txt` |
| `python-dotenv` | `1.0.1` | Lectura de archivo de entorno `.env` local | `requirements.txt` |
| `groq` | `>=0.11.0` | Cliente oficial para el Asistente Pepito IA en Groq | `requirements.txt` |
| `google-generativeai` | `0.8.3` | SDK de Google Gemini (servicio IA legado/opcional) | `requirements.txt` |
| `google-api-python-client` | `2.149.0` | Cliente REST de la API de Google Calendar v3 | `requirements.txt` |
| `google-auth-httplib2` | `0.2.0` | Transporte HTTP autenticado para Google APIs | `requirements.txt` |
| `google-auth-oauthlib` | `1.2.1` | Flujo de autorización OAuth2 web de Google | `requirements.txt` |

*(Respaldo: `requirements.txt` líneas 1-18)*.

---

## 4. ESTRUCTURA DEL PROYECTO Y ORGANIZACIÓN DE ARCHIVOS

### 4.1 Árbol de directorios completo comentado

```text
gestor-pepito-flask/
├── Agent.md                     # Especificación técnica, guía y fases de desarrollo del proyecto
├── PROJECT_KNOWLEDGE_BASE.md    # [ESTE DOCUMENTO] Base de conocimiento maestra integral del sistema
├── requirements.txt             # Manifiesto de dependencias Python con versiones exactas
├── .env.example                 # Plantilla documentada de variables de entorno requeridas
├── .env                         # Variables de entorno locales reales (ignorado en git)
├── .gitignore                   # Exclusiones de Git (venv, caches, archivos sensibles, uploads)
├── wsgi.py                      # Punto de entrada WSGI para servidores de producción (Gunicorn / Render)
├── run.py                       # Punto de entrada de ejecución del servidor Flask (python run.py)
├── migrations/                  # Directorio de control de versiones de BD de Alembic / Flask-Migrate
│   ├── alembic.ini              # Configuración de registro y ejecución de Alembic
│   ├── env.py                   # Script de integración entre Alembic y la extensión Flask-Migrate
│   ├── README                   # Documentación estándar del directorio de migraciones
│   ├── script.py.mako           # Plantilla Mako para generación de nuevas revisiones
│   └── versions/                # Historial versionado de migraciones
│       └── 0001_inicial.py      # Migración inicial que crea las 6 tablas relacionales
└── app/                         # Paquete principal del código fuente de la aplicación
    ├── __init__.py              # Application Factory (create_app), extensiones, comandos y filtros
    ├── config.py                # Clase Config, constructor de URI MySQL y constantes del sistema
    ├── extensions.py            # Instancias desacopladas de SQLAlchemy, Migrate y LoginManager
    ├── models.py                # Modelos ORM: User, Project, Task, Subtask, ChatConversation, ChatMessage
    ├── seed.py                  # Script y comando CLI 'flask seed' idempotente (Marcia + 3 proyectos)
    ├── blueprints/              # Módulos funcionales desacoplados mediante Flask Blueprints
    │   ├── __init__.py          # Inicializador de paquete de blueprints
    │   ├── auth.py              # Rutas /auth/login, /auth/register, /auth/logout
    │   ├── dashboard.py         # Ruta principal / con métricas operativas reales
    │   ├── projects.py          # CRUD de proyectos /projects, catálogo de íconos y borrado seguro
    │   ├── tasks.py             # CRUD de tareas /tasks, parseo de fechas y checklist AJAX de subtareas
    │   ├── chat.py              # Asistente IA /chat, historial, renombrado y creación de tareas
    │   ├── calendar_bp.py       # Cuadrícula mensual /calendar, OAuth2 de Google y sincronización
    │   └── settings.py          # Ajustes /settings: perfil, password, 5 temas y subida de avatar
    ├── services/                # Capa de servicios para integraciones de lógica externa
    │   ├── __init__.py          # Inicializador de paquete de servicios
    │   ├── groq_service.py      # Integración con Groq API, contexto, prompts y parseo de task_action
    │   ├── google_calendar.py   # Integración OAuth2 y API de Google Calendar v3
    │   └── gemini_service.py    # Integración con Google Gemini (servicio IA legado/opcional)
    ├── static/                  # Archivos estáticos servidos al navegador
    │   ├── css/
    │   │   └── style.css        # Hoja de estilos principal (paletas, temas, animaciones, chat, calendario)
    │   ├── js/
    │   │   └── app.js           # Lógica cliente (subtareas dinámicas, AJAX checklist, temas, modales)
    │   └── uploads/             # Archivos multimedia subidos por los usuarios
    │       └── avatars/         # Directorio de fotos de perfil (con .gitkeep)
    └── templates/               # Plantillas Jinja2 organizadas por módulo
        ├── base.html            # Layout maestro con sidebar, navegación responsiva y mensajes flash
        ├── auth/
        │   ├── login.html       # Vista de inicio de sesión con marca y opción remember
        │   └── register.html    # Vista de registro de nuevos usuarios
        ├── dashboard/
        │   └── index.html       # Vista de métricas, tarjetas de proyectos y tareas prioritarias
        ├── projects/
        │   ├── index.html       # Listado de proyectos con indicadores y conteo de tareas
        │   └── form.html        # Formulario de creación/edición con selector de color e íconos
        ├── tasks/
        │   ├── index.html       # Listado de tareas con filtros, tarjetas y checklist interactivo
        │   └── form.html        # Formulario de tarea con soporte para lista dinámica de subtareas
        ├── chat/
        │   └── index.html       # Panel de mensajería con Pepito IA, historial lateral y sugerencias
        ├── calendar/
        │   └── index.html       # Vista de calendario mensual con píldoras de filtro e integración Google
        └── settings/
            └── index.html       # Vista de perfil, cambio de clave, selector de temas y subida de avatar
```

### 4.2 Responsabilidad detallada por módulo y archivo clave
- **`wsgi.py`**: Punto de entrada WSGI estándar para servidores HTTP de producción (Gunicorn / Render / uWSGI). Instancia la aplicación con `app = create_app()` y expone la variable de nivel de módulo `app` para el comando `gunicorn wsgi:app`.
- **`run.py`**: Punto de entrada para ejecución local o en desarrollo. Instancia la aplicación con `app = create_app()` y ejecuta `app.run(host="0.0.0.0", port=port, debug=debug)` leyendo el puerto de la variable `PORT` (por defecto `5000`) y `FLASK_DEBUG`.
- **`app/__init__.py`**: Contiene la función fábrica `create_app(config_class=Config)`. Inicializa las extensiones (`db`, `migrate`, `login_manager`), registra los modelos, ejecuta de forma segura la creación automática de tablas (`db.create_all()`) dentro del contexto de la app para aprovisionar bases de datos remotas en el primer despliegue, registra el comando CLI `flask seed`, registra el filtro Jinja global `project_icon` y asocia los 7 blueprints del sistema con sus respectivos prefijos de ruta.
- **`app/config.py`**: Carga el archivo `.env` vía `load_dotenv()`. Define la función `build_database_uri()` que construye la URI de MySQL a partir de variables individuales o de `DATABASE_URL` (convirtiendo automáticamente esquemas `mysql://` a `mysql+pymysql://` para compatibilidad con servicios PaaS). Define la función `build_engine_options()` que configura `pool_recycle: 280`, `pool_pre_ping: True` y detecta conexiones hacia TiDB Cloud Serverless o que requieran TLS/SSL para inyectar `connect_args['ssl']` mediante `ssl.create_default_context()` de Python. Define la clase `Config` con secretos, límites de subida de archivos (2 MB), extensiones permitidas, catálogo de temas y credenciales de APIs externas.
- **`app/extensions.py`**: Mantiene las instancias desacopladas de `db = SQLAlchemy()`, `migrate = Migrate()` y `login_manager = LoginManager()`. Configura la ruta de redirección no autenticada en `auth.login`.
- **`app/models.py`**: Declara las 6 entidades del modelo relacional con SQLAlchemy (`User`, `Project`, `Task`, `Subtask`, `ChatConversation`, `ChatMessage`), incluyendo métodos de ayuda como `set_password()`, `check_password()`, `ordered_subtasks`, `subtasks_progress_percent`, etc.
- **`app/seed.py`**: Proporciona el comando `flask seed` y la función `run_seed()`. Crea de manera idempotente a la usuaria Marcia Guzmán con contraseña hasheada y registra los tres proyectos oficiales con sus colores e íconos.

---

## 5. ARQUITECTURA DEL SISTEMA

### 5.1 Patrón arquitectónico general
El sistema sigue una arquitectura en capas tradicional y robusta para aplicaciones web en Python, implementando los patrones:
1. **Application Factory:** La aplicación Flask no se instancia globalmente, sino a través de `create_app()`, lo que facilita la modularidad, pruebas automatizadas y desacoplamiento de configuraciones.
2. **Blueprints (Modularidad vertical por dominio):** Cada área funcional (Autenticación, Proyectos, Tareas, Dashboard, Chat, Calendario, Ajustes) reside en un Blueprint independiente con sus propias rutas y lógica de presentación.
3. **Service Layer (Capa de Servicios):** Las integraciones con servicios externos que implican llamadas HTTP, SDKs o algoritmos complejos (Groq, Google Calendar, Gemini) se encapsulan en clases especializadas dentro de `app/services/`, evitando que los controladores (Blueprints) contengan lógica de bajo nivel.
4. **Server-Side Rendering (SSR) con hidratación JS progresiva:** Las páginas se generan en el servidor mediante Jinja2. Las interacciones ricas (como alternar subtareas o enviar mensajes de chat) usan peticiones AJAX (`fetch()`) con degradación fluida a envíos POST de formularios tradicionales.

### 5.2 Capas del software y responsabilidades

```text
┌─────────────────────────────────────────────────────────────┐
│                       CLIENTE WEB                           │
│  Navegador Desktop / Móvil (Bootstrap 5.3 + app.js + CSS)  │
└──────────────────────────────┬──────────────────────────────┘
                               │ Peticiones HTTP / AJAX (JSON / Form Data)
                               ▼
┌─────────────────────────────────────────────────────────────┐
│                 CAPA DE CONTROLADORES (FLASK)                │
│    Blueprints: auth, dashboard, projects, tasks, chat,      │
│                calendar_bp, settings                        │
│    Filtros Jinja (project_icon) + Flask-Login (@login_req)  │
└──────────────┬───────────────────────────────┬──────────────┘
               │                               │
               ▼                               ▼
┌──────────────────────────────┐ ┌─────────────────────────────┐
│     CAPA DE MODELO Y ORM     │ │      CAPA DE SERVICIOS      │
│   SQLAlchemy Models (MySQL)  │ │  GroqService (Pepito IA)    │
│  User, Project, Task,        │ │  GoogleCalendarService      │
│  Subtask, ChatConversation,  │ │  GeminiService (Legado)     │
│  ChatMessage                 │ └──────────────┬──────────────┘
└──────────────┬───────────────┘                │
               │                                │
               ▼                                ▼
┌──────────────────────────────┐ ┌─────────────────────────────┐
│     BASE DE DATOS (MYSQL)    │ │      SERVICIOS EXTERNOS     │
│    Tablas relacionales con   │ │  - Groq Cloud API           │
│    Alembic Migrations        │ │  - Google Calendar API v3   │
│                              │ │  - Google Gemini API        │
└──────────────────────────────┘ └─────────────────────────────┘
```

### 5.3 Diagrama de arquitectura del sistema (Mermaid)

```mermaid
graph TD
    subgraph Cliente["Capa de Presentación (Frontend)"]
        UI_Desktop["Vistas Desktop (Sidebar Fija)"]
        UI_Mobile["Vistas Móviles (TopBar + Offcanvas)"]
        Client_JS["app.js (AJAX Checklist, Temas, Sugerencias)"]
        Bootstrap_CSS["style.css + Bootstrap 5.3.3"]
    end

    subgraph PaaS_Render["Servicio Web PaaS - Render (Virginia us-east)"]
        Gunicorn["Gunicorn WSGI Server (2 Workers, port $PORT)"]
        subgraph Backend_Flask["Capa de Aplicación Flask (wsgi:app)"]
            Factory["create_app() (db.create_all() idempotente)"]
            Config_Module["Config & build_engine_options() (pool_recycle=280)"]
            Auth_BP["Blueprint auth (/auth)"]
            Dash_BP["Blueprint dashboard (/)"]
            Proj_BP["Blueprint projects (/projects)"]
            Task_BP["Blueprint tasks (/tasks)"]
            Chat_BP["Blueprint chat (/chat)"]
            Cal_BP["Blueprint calendar (/calendar)"]
            Set_BP["Blueprint settings (/settings)"]
        end
        subgraph Servicios["Capa de Servicios de Integración"]
            Groq_Svc["GroqService (app/services/groq_service.py)"]
            GCal_Svc["GoogleCalendarService (app/services/google_calendar.py)"]
            Gemini_Svc["GeminiService (app/services/gemini_service.py)"]
        end
    end

    subgraph Persistencia_Cloud["Capa de Datos Cloud Serverless (AWS us-east-1)"]
        ORM["SQLAlchemy ORM (pool_recycle=280, pool_pre_ping=True)"]
        Alembic["Flask-Migrate (Alembic 0002_avatar_data_url)"]
        TiDB_DB[("TiDB Cloud Serverless (MySQL 8.0, port 4000) users.avatar_url LONGTEXT")]
    end

    subgraph APIs_Externas["Servicios Cloud Externos"]
        Groq_Cloud["Groq Cloud API (openai/gpt-oss-20b)"]
        Google_Cloud["Google Calendar OAuth2 & API v3 (Callback en Render)"]
    end

    UI_Desktop --> Gunicorn
    UI_Mobile --> Gunicorn
    Gunicorn --> Factory
    Factory --> Auth_BP
    Factory --> Dash_BP
    Factory --> Proj_BP
    Factory --> Task_BP
    Factory --> Chat_BP
    Factory --> Cal_BP
    Factory --> Set_BP

    Client_JS --> Task_BP
    Client_JS --> Chat_BP

    Backend_Flask --> ORM
    Chat_BP --> Groq_Svc
    Cal_BP --> GCal_Svc
    Task_BP --> GCal_Svc
    Set_BP --> ORM

    Groq_Svc --> Groq_Cloud
    Groq_Svc -.-> GCal_Svc
    GCal_Svc --> Google_Cloud

    ORM -- "TLS 1.2+ SSL Context" --> TiDB_DB
    Alembic -- "TLS 1.2+ SSL Context" --> TiDB_DB
```

### 5.4 Diagrama de componentes de software (Mermaid)

```mermaid
graph LR
    subgraph Componentes_Principales
        AppInit["app/__init__.py"]
        ConfigPy["app/config.py"]
        ExtensionsPy["app/extensions.py"]
        ModelsPy["app/models.py"]
    end

    subgraph Blueprints_Routing
        BP_Auth["auth.py"]
        BP_Dashboard["dashboard.py"]
        BP_Projects["projects.py"]
        BP_Tasks["tasks.py"]
        BP_Chat["chat.py"]
        BP_Calendar["calendar_bp.py"]
        BP_Settings["settings.py"]
    end

    subgraph External_Services
        Svc_Groq["groq_service.py"]
        Svc_GCal["google_calendar.py"]
    end

    AppInit --> BP_Auth
    AppInit --> BP_Dashboard
    AppInit --> BP_Projects
    AppInit --> BP_Tasks
    AppInit --> BP_Chat
    AppInit --> BP_Calendar
    AppInit --> BP_Settings

    BP_Projects --> ModelsPy
    BP_Tasks --> ModelsPy
    BP_Tasks --> Svc_GCal
    BP_Chat --> ModelsPy
    BP_Chat --> Svc_Groq
    BP_Calendar --> ModelsPy
    BP_Calendar --> Svc_GCal
    BP_Dashboard --> ModelsPy

    Svc_Groq --> ModelsPy
    Svc_Groq --> Svc_GCal
```

### 5.5 Flujo de datos de extremo a extremo
1. **Petición del usuario:** El usuario realiza una acción en el navegador (ejemplo: crear una tarea, enviar un mensaje en el chat, marcar un checklist o cambiar de tema).
2. **Recepción en WSGI / Flask:** El servidor Flask recibe la petición HTTP (GET/POST) o AJAX (JSON).
3. **Autenticación y Seguridad:** `LoginManager` valida la cookie de sesión (`@login_required`). Si no está autenticado, redirige a `/auth/login` con mensaje flash explicativo.
4. **Procesamiento en Blueprint:** La función correspondiente en el Blueprint procesa los parámetros, valida los datos (campos obligatorios, formatos de fecha, slugs, límites de tamaño) y consulta o modifica el estado mediante SQLAlchemy.
5. **Invocación de Servicios (si aplica):**
   - En el chat, se construye el contexto vivo del usuario y se envía a Groq API. Si la respuesta contiene el bloque `task_action`, se persiste la nueva tarea y se invoca la sincronización en Google Calendar.
   - En tareas o calendario, si la tarea tiene `due_date` y el usuario tiene un `google_refresh_token`, se contacta la API de Google Calendar v3 para registrar o actualizar el evento.
6. **Persistencia Transaccional:** SQLAlchemy ejecuta `db.session.add()`, `flush()` y `commit()`. En caso de excepción, se realiza `rollback()`.
7. **Renderizado de Respuesta:** Se genera la plantilla HTML con Jinja2 o se retorna un payload estructurado `jsonify({"ok": True, ...})`.

### 5.6 Diagramas de secuencia de flujos críticos (Mermaid)

#### Flujo Crítico 1: Consulta y creación de tarea mediante Asistente Pepito IA

```mermaid
sequenceDiagram
    autonumber
    actor Marcia as Usuaria (Marcia)
    participant UI as Navegador Web (chat/index.html)
    participant ChatBP as chat_bp (app/blueprints/chat.py)
    participant GroqSvc as GroqService (app/services/groq_service.py)
    participant GroqAPI as API Groq Cloud (Llama/GPT-OSS)
    participant DB as Base de Datos MySQL
    participant GCalSvc as GoogleCalendarService

    Marcia->>UI: Escribe "Crea tarea urgente comprar insumos en El Rinconcito de Emiliano para mañana a las 10:00"
    UI->>ChatBP: POST /chat/send (message, conversation_id)
    ChatBP->>DB: Guarda mensaje del usuario (ChatMessage, sender='user')
    ChatBP->>GroqSvc: build_user_context(current_user)
    GroqSvc->>DB: Consulta proyectos, métricas y tareas activas
    DB-->>GroqSvc: Retorna datos reales del usuario
    ChatBP->>GroqSvc: generate_reply(message_text, context)
    GroqSvc->>GroqAPI: POST /chat/completions (system_prompt con proyectos reales + prompt usuario)
    GroqAPI-->>GroqSvc: Respuesta con texto y bloque ```task_action {"action": "create_task", ...}```
    GroqSvc->>GroqSvc: process_task_actions(): extrae JSON y limpia texto visible
    GroqSvc->>DB: INSERT INTO tasks (title, project_id, user_id, priority, due_date)
    DB-->>GroqSvc: Retorna new_task.id
    alt Usuario vinculado a Google Calendar y due_date presente
        GroqSvc->>GCalSvc: sync_task_event(new_task)
        GCalSvc-->>GroqSvc: Retorna google_event_id
        GroqSvc->>DB: UPDATE tasks SET google_event_id=..., sync_pending=0
    end
    DB-->>GroqSvc: Transacción confirmada (db.session.commit())
    GroqSvc-->>ChatBP: clean_reply + confirmación de tarea creada
    ChatBP->>DB: Guarda mensaje del asistente (ChatMessage, sender='assistant')
    ChatBP-->>UI: Redirección /chat/?conversation_id=X (o JSON)
    UI-->>Marcia: Muestra respuesta de Pepito IA con badge de confirmación de creación
```

#### Flujo Crítico 2: Marcado interactivo de subtarea en checklist (AJAX)

```mermaid
sequenceDiagram
    autonumber
    actor Marcia as Usuaria (Marcia)
    participant UI as Navegador Web (tasks/index.html)
    participant AppJS as app.js (EventListener change)
    participant TaskBP as tasks_bp (app/blueprints/tasks.py)
    participant DB as Base de Datos MySQL

    Marcia->>UI: Marca checkbox de subtarea #2
    UI->>AppJS: Evento change en .subtask-toggle-checkbox
    AppJS->>TaskBP: fetch POST /tasks/subtasks/12/toggle (is_completed: true, headers: Accept: application/json)
    TaskBP->>DB: SELECT subtask JOIN task WHERE subtask.id=12 AND task.user_id=current_user.id
    DB-->>TaskBP: Retorna objeto Subtask
    TaskBP->>DB: subtask.is_completed = True; db.session.commit()
    TaskBP->>TaskBP: Calcula progreso (subtasks_completed, progress_percent)
    TaskBP-->>AppJS: HTTP 200 JSON {"ok": true, "is_completed": true, "progress_percent": 67, ...}
    AppJS->>UI: Actualiza texto "2/3 completadas", barra de progreso y clase tachada sin recargar página
    UI-->>Marcia: Feedback visual instantáneo
```

#### Flujo Crítico 3: Vinculación OAuth2 con Google Calendar

```mermaid
sequenceDiagram
    autonumber
    actor Marcia as Usuaria (Marcia)
    participant UI as Navegador Web (calendar/index.html)
    participant CalBP as calendar_bp (app/blueprints/calendar_bp.py)
    participant GCalSvc as GoogleCalendarService
    participant GoogleAuth as Servidor OAuth2 de Google
    participant DB as Base de Datos MySQL

    Marcia->>UI: Clic en "Conectar con Google"
    UI->>CalBP: GET /calendar/connect
    CalBP->>GCalSvc: get_authorization_url()
    GCalSvc-->>CalBP: Retorna auth_url con prompt='consent' y access_type='offline'
    CalBP->>CalBP: Guarda oauth_state en sesión de Flask
    CalBP-->>UI: Redirección 302 hacia accounts.google.com
    UI->>GoogleAuth: Presenta pantalla de consentimiento a Marcia
    Marcia->>GoogleAuth: Otorga permisos para Calendar Events
    GoogleAuth-->>UI: Redirige a redirect_uri (/calendar/oauth/callback?code=XYZ&state=ABC)
    UI->>CalBP: GET /calendar/oauth/callback?code=XYZ&state=ABC
    CalBP->>GCalSvc: exchange_code_for_token(code, state)
    GCalSvc->>GoogleAuth: Canjea authorization_code por tokens
    GoogleAuth-->>GCalSvc: Retorna Credentials con refresh_token
    GCalSvc-->>CalBP: Retorna refresh_token
    CalBP->>DB: UPDATE users SET google_refresh_token=... WHERE id=current_user.id
    DB-->>CalBP: Commit exitoso
    CalBP-->>UI: Flash "¡Cuenta de Google Calendar vinculada con éxito!" y redirige a /calendar/
    UI-->>Marcia: Muestra badge verde "Google Calendar: Conectado"
```

---

## 6. MÓDULOS Y COMPONENTES DEL SISTEMA

### 6.1 Núcleo de la aplicación (`app/__init__.py`, `config.py`, `extensions.py`)
- **`app/config.py`**:
  - `build_database_uri()`: Detecta `DATABASE_URL` o ensambla a partir de `MYSQL_USER`, `MYSQL_PASSWORD`, `MYSQL_HOST`, `MYSQL_PORT` y `MYSQL_DATABASE`. Normaliza `mysql://` a `mysql+pymysql://`.
  - `build_engine_options()`: Opciones del motor SQLAlchemy con `pool_recycle: 280`, `pool_pre_ping: True` y soporte TLS/SSL para TiDB Cloud Serverless (`ssl.create_default_context()`).
  - Clase `Config`:
    - `SECRET_KEY`: Llave de firmado de sesiones (por defecto: `dev-secret-key-gestor-pepito`).
    - `SQLALCHEMY_DATABASE_URI`: URI de la base de datos MySQL / TiDB Cloud.
    - `SQLALCHEMY_ENGINE_OPTIONS`: Diccionario generado por `build_engine_options()`.
    - `SQLALCHEMY_TRACK_MODIFICATIONS`: Desactivado (`False`) para optimizar rendimiento.
    - `AVAILABLE_THEMES`: Lista de temas válidos (`default`, `ocean`, `forest`, `sunset`, `emprendedora`).
    - `MAX_AVATAR_SIZE_BYTES`: 2,097,152 bytes (2 MB).
    - `ALLOWED_AVATAR_EXTENSIONS`: `{"png", "jpg", "jpeg", "webp"}`.
    - `GROQ_API_KEY`: Clave del proveedor de IA.
    - `GROQ_MODEL`: Modelo configurado (por defecto: `openai/gpt-oss-20b`).
    - `GEMINI_API_KEY`: Clave para Google Gemini (legado).
    - `GEMINI_MODEL`: Modelo Gemini (por defecto: `gemini-1.5-flash`).
    - `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET`, `GOOGLE_REDIRECT_URI`: Credenciales OAuth2 de Google.
- **`app/extensions.py`**: Instancias `db`, `migrate`, `login_manager`. Establece categoría flash de advertencia y mensaje de redirección para usuarios no autenticados.
- **`app/__init__.py`**: Función `create_app()`. Registra modelos, ejecuta `db.create_all()` dentro de `app.app_context()` para auto-aprovisionar tablas sin errores en despliegues limpios, registra filtro Jinja `project_icon` llamando a `resolve_project_icon` de `projects.py`, registra el comando `flask seed` y asocia los 7 blueprints del sistema con prefijos `/auth`, `/projects`, `/tasks`, `/chat`, `/calendar`, `/settings` y el dashboard en `/`.

### 6.2 Módulo de Autenticación (`app/blueprints/auth.py`)
- **Propósito:** Manejo del ciclo de vida de la sesión del usuario.
- **Funciones y Rutas:**
  - `login()` (`GET`, `POST` en `/auth/login`): Recibe credenciales (`email`, `password`), valida campos, ejecuta `check_password()` y autentica la sesión mediante `login_user(user, remember=remember)`. Sanitiza redirecciones con `next_page.startswith('/')` para prevenir ataques de Open Redirect.
  - `register()` (`GET`, `POST` en `/auth/register`): Recibe `full_name`, `email`, `password`. Valida que la contraseña tenga mínimo 6 caracteres, verifica unicidad del correo electrónico, asigna el tema `emprendedora` por defecto y persiste el nuevo usuario hasheando la contraseña.
  - `logout()` (`GET` en `/auth/logout`): Decorado con `@login_required`, invoca `logout_user()` y redirige al login con mensaje informativo.

### 6.3 Módulo de Panel de Control (`app/blueprints/dashboard.py`)
- **Propósito:** Ofrecer un resumen ejecutivo en tiempo real de la actividad y prioridades del usuario autenticado.
- **Funciones y Rutas:**
  - `index()` (`GET` en `/`): Decorado con `@login_required`.
    - Realiza consultas agregadas en MySQL mediante SQLAlchemy para obtener tareas pendientes (`status="pendiente"`), en progreso (`status="en_progreso"`) y completadas (`status="completada"`).
    - Determina las tareas urgentes activas (`priority="urgente"` y no completadas).
    - Calcula las tareas que vencen en el día actual comparando contra un rango UTC de inicio (00:00:00) y fin de jornada (23:59:59).
    - Obtiene una lista corta de las próximas 6 tareas activas ordenadas por prioridad (urgente=1, alta=2, media=3, baja=4) y fecha de vencimiento más próxima (`due_date.asc()`).
    - Itera sobre los proyectos accesibles del usuario (`get_accessible_projects`) para calcular el conteo individual de tareas pendientes, en progreso y completadas por cada negocio.

### 6.4 Módulo de Emprendimientos y Proyectos (`app/blueprints/projects.py`)
- **Propósito:** Gestión completa (CRUD) de los emprendimientos de la usuaria, resolución de íconos visuales y protección de integridad referencial.
- **Constantes y Utilidades:**
  - `HEX_COLOR_RE`: Expresión regular `^#[0-9A-Fa-f]{6}$` para validar colores hexadecimales.
  - `LEGACY_ICON_MAP`: Mapeo de compatibilidad para los íconos del seed original (`UtensilsCrossed` → `bi-cup-hot-fill`, `Sprout` → `bi-flower1`, `PartyPopper` → `bi-balloon-fill`).
  - `PROJECT_ICON_CATALOG`: Catálogo visual con 24 íconos de Bootstrap Icons con ID y etiqueta en español (Gastronomía, Repostería, Plantas/Bichos, Naturaleza, Fiesta/Eventos, Juegos, Tienda, Ventas, Negocio, Regalos, Bienestar, Destacado, Hogar, Reparto, Educación, Taller, Fotografía, Música, Deporte, Arte/Diseño, Ideas, Premium, Difusión, Innovación).
  - `resolve_project_icon(icon_value)`: Convierte el valor almacenado en BD en una clase válida de Bootstrap Icons.
  - `generate_slug(text)`: Convierte cadenas con tildes y mayúsculas en identificadores URL limpios (ej. "El Rinconcito de Emiliano" → "el-rinconcito-de-emiliano").
  - `get_accessible_projects(user_id)`: Retorna proyectos pertenecientes al usuario (`user_id == current_user.id`) o globales (`user_id IS NULL`).
- **Funciones y Rutas:**
  - `list_projects()` (`GET` en `/projects/`): Lista emprendimientos con estadísticas calculadas de tareas asociadas.
  - `create_project()` (`GET`, `POST` en `/projects/create`): Valida nombre obligatorio, valida formato hexadecimal de color, verifica unicidad de slug y crea el registro asociado a `current_user.id`.
  - `edit_project(project_id)` (`GET`, `POST` en `/projects/<id>/edit`): Modifica los datos asegurando que el nuevo slug no colisione con otro proyecto existente.
  - `delete_project(project_id)` (`POST` en `/projects/<id>/delete`): **Regla de Borrado Seguro:** Consulta `project.tasks.count()`. Si existen tareas asociadas, bloquea la acción, emite una advertencia de categoría `danger` y rechaza la eliminación, evitando borrados accidentales en cascada.

### 6.5 Módulo de Tareas y Subtareas (`app/blueprints/tasks.py`)
- **Propósito:** Gestión operativa de tareas, fechas de vencimiento, filtros combinados y checklist interactivo de subtareas.
- **Constantes y Utilidades:**
  - `parse_due_date(date_str)`: Analizador robusto de cadenas temporales que soporta 9 formatos (ISO completo, ISO con minutos, YYYY-MM-DD, formatos con barras y guiones).
  - `parse_subtasks_from_form(form_data, existing_task)`: Extrae listas dinámicas de títulos, IDs y estados de completitud preservando el orden (`sort_order`).
  - `sync_task_subtasks(task, parsed_subtasks)`: Sincroniza la tabla `subtasks` respetando inserciones, actualizaciones y eliminaciones de pasos descartados.
- **Funciones y Rutas:**
  - `list_tasks()` (`GET` en `/tasks/`): Lista tareas del usuario autenticado admitiendo filtros por proyecto (`project_id`) y estado (`status`). Ordena primero las tareas no completadas y por fecha de vencimiento ascendente.
  - `create_task()` (`GET`, `POST` en `/tasks/create`): Registra la tarea y sus subtareas. Si tiene fecha límite y el usuario tiene Google Calendar conectado, invoca automáticamente `GoogleCalendarService.sync_task_event()`.
  - `edit_task(task_id)` (`GET`, `POST` en `/tasks/<id>/edit`): Actualiza campos y subtareas. Si se modificó la fecha de vencimiento, sincroniza el evento en Google Calendar; si la fecha fue eliminada y existía evento en Google, solicita el borrado del evento en Google Calendar.
  - `toggle_subtask(subtask_id)` (`POST` en `/tasks/subtasks/<id>/toggle` y `/tasks/<task_id>/subtasks/<id>/toggle`): Alterna el estado `is_completed`. Soporta invocación AJAX retornando JSON con el conteo y porcentaje actualizado, o envío tradicional con redirección.
  - `add_subtask(task_id)` (`POST` en `/tasks/<id>/subtasks/add`): Añade rápidamente un nuevo paso al final de la lista de subtareas de una tarea existente.
  - `change_status(task_id)` (`POST` en `/tasks/<id>/status`): Acción rápida desde botones de la interfaz para marcar como completada o alternar estado.
  - `delete_task(task_id)` (`POST` en `/tasks/<id>/delete`): Elimina la tarea y, si estaba sincronizada con Google Calendar, intenta remover el evento externo en segundo plano.

### 6.6 Módulo de Asistente Conversacional IA (`app/blueprints/chat.py`)
- **Propósito:** Interfaz conversacional con "Pepito IA", gestión de hilos de chat y creación de tareas desde lenguaje natural.
- **Funciones y Rutas:**
  - `chat_home()` (`GET` en `/chat/`): Muestra la conversación activa (o la más reciente) y el historial de hasta 20 conversaciones del usuario. Informa si la IA está configurada y qué modelo está activo.
  - `new_conversation()` (`POST` en `/chat/new`): Crea un nuevo hilo de chat, reutilizando la última conversación si ya estaba vacía para evitar hilos huérfanos.
  - `send_message()` (`GET`, `POST` en `/chat/send`):
    - Recibe el mensaje de la usuaria vía JSON o formulario estándar.
    - Genera un título automático para la conversación si es el primer mensaje (`generate_conversation_title`, máx. 48 caracteres).
    - Invoca `build_user_context(current_user)` para recopilar proyectos reales y tareas pendientes.
    - Persiste el mensaje del usuario en `chat_messages`.
    - Llama a `GroqService.generate_reply()`, el cual ejecuta inferencia en Groq y procesa cualquier bloque `task_action` de creación de tareas.
    - Persiste la respuesta del asistente en `chat_messages` y actualiza la marca temporal `updated_at` de la conversación.
    - Retorna JSON con la información de las tareas creadas o redirige con mensajes flash explicativos.
  - `rename_conversation(conversation_id)` (`POST` en `/chat/<id>/rename`): Permite a la usuaria asignar un título personalizado de hasta 120 caracteres a la conversación.
  - `delete_conversation(conversation_id)` (`POST` en `/chat/<id>/delete`): Elimina la conversación y sus mensajes asociados.

### 6.7 Módulo de Calendario y Agenda (`app/blueprints/calendar_bp.py`)
- **Propósito:** Visualización mensual en cuadrícula de compromisos, filtrado interactivo y sincronización con Google Calendar.
- **Funciones y Rutas:**
  - `calendar_view()` (`GET` en `/calendar/`):
    - Construye la matriz de semanas del mes solicitado mediante el módulo estándar `calendar.Calendar(firstweekday=0)` (semana comenzando en lunes).
    - Consulta las tareas con fecha límite que caigan dentro de los días visibles en la cuadrícula, permitiendo filtrar por proyecto con `?project_id=X`.
    - Agrupa tareas por fecha exacta (`tasks_by_date`).
    - Genera el listado cronológico específico de tareas del mes.
    - Verifica el estado de vinculación (`current_user.google_refresh_token`).
  - `google_connect()` (`GET` en `/calendar/connect`): Inicia el flujo OAuth2 redirigiendo a la pantalla de consentimiento de Google.
  - `google_callback()` (`GET` en `/calendar/oauth/callback`): Recibe el código de autorización devuelto por Google, canjea el `refresh_token` persistente y lo almacena en el registro del usuario.
  - `google_disconnect()` (`GET` en `/calendar/disconnect`): Limpia el `google_refresh_token` del usuario desvinculando el servicio.
  - `google_sync()` (`GET`, `POST` en `/calendar/sync`): Sincroniza manualmente todas las tareas pendientes con fecha hacia el calendario principal de Google Calendar, reportando cuántas fueron sincronizadas con éxito o presentaron error.

### 6.8 Módulo de Ajustes y Personalización (`app/blueprints/settings.py`)
- **Propósito:** Administración del perfil, seguridad, tema visual y avatar de la usuaria con persistencia directa en base de datos.
- **Constantes:** `THEME_CATALOG` con los 5 temas visuales, límites de 2 MB (`MAX_AVATAR_BYTES`), extensiones permitidas (`png, jpg, jpeg, webp`) y mapeo a tipos MIME (`MIME_BY_EXTENSION`).
- **Funciones y Rutas:**
  - `settings_view()` (`GET` en `/settings/`): Renderiza la pantalla de ajustes con los 5 temas visuales, formulario de avatar y datos personales.
  - `update_profile()` (`POST` en `/settings/profile`): Actualiza `full_name` y `email`, verificando que ningún otro usuario tenga el mismo correo.
  - `update_password()` (`POST` en `/settings/password`): Valida la contraseña actual con `check_password()`, verifica longitud mínima de 6 caracteres y coincidencia de confirmación, actualizando el hash con `set_password()`.
  - `update_theme()` (`POST` en `/settings/theme`): Valida y guarda el tema visual en `current_user.theme`.
  - `update_avatar()` (`POST` en `/settings/avatar`):
    - Acción `upload`: Valida extensión (`png, jpg, jpeg, webp`) y tamaño (máx. 2 MB). Codifica la imagen en Base64 bajo el formato Data URI (`data:image/<tipo>;base64,...`) y la guarda de manera persistente en el campo `avatar_url` (tipo `Text` / `LONGTEXT`) de la base de datos, garantizando que el avatar se preserve sin pérdidas cuando el servidor efímero en Render se reinicia o entra en reposo. Limpia cualquier archivo físico local residual del disco si existía previamente.
    - Acción `remove`: Limpia cualquier archivo físico anterior en disco si existía y establece `avatar_url = None` en la base de datos, reactivando de inmediato la generación de iniciales en la barra lateral y ajustes.

### 6.9 Servicio de IA Groq (`app/services/groq_service.py`)
- **Propósito:** Motor conversacional y de ejecución para "Pepito IA".
- **Características clave:**
  - `build_user_context(user)`: Construye un diccionario exhaustivo con fecha y hora actual formateada en español, lista de emprendimientos accesibles (ID, nombre, descripción), resumen numérico de métricas y tareas activas ordenadas por urgencia (limitadas por defecto a 25 para no sobrecargar tokens), más el historial reciente de mensajes.
  - `build_system_instruction(context)`: Genera un prompt de sistema blindado en español que define el rol de Pepito IA, prohíbe inventar proyectos que no figuren en la lista, instruye responder con las tareas reales y define el protocolo de emisión de acciones con el bloque `task_action`.
  - `_call_groq_model()` y modelos de fallback: Utiliza el SDK oficial `groq` y, si no está instalado, cuenta con fallback HTTPS directo vía `urllib.request`. Admite lista de modelos candidatos con reintento automático si un modelo configurado no está disponible, fue descontinuado o devuelve error 404.
    - **Verificación exacta en código:** En `app/services/groq_service.py` (líneas 38-42), la tupla `FALLBACK_GROQ_MODELS` está definida literalmente como:
      ```python
      DEFAULT_GROQ_MODEL = "openai/gpt-oss-20b"
      FALLBACK_GROQ_MODELS = (
          "openai/gpt-oss-20b",
          "openai/gpt-oss-120b",
          "qwen/qwen3.8-27b",
      )
      ```
    - *Nota técnica sobre nomenclatura:* El identificador `qwen/qwen3.8-27b` figura textualmente así en el código fuente. El bloque de control de errores captura excepciones con `model_not_found`, `decommissioned`, `does not exist`, `do not have access` o `404` y avanza fluidamente hacia los demás modelos de la lista sin interrumpir la experiencia de usuario.
  - `process_task_actions(raw_reply, user_id)`: Detecta bloques `task_action` o `json` con expresión regular, parsea los parámetros (`project_id`, `title`, `priority`, `due_date`, `description`), resuelve el proyecto real accesible, limpia el código técnico del texto visible para la usuaria, inserta la tarea en base de datos y la sincroniza con Google Calendar si corresponde.
  - `_sanitize_error_message()`: Sanitiza mensajes de error impidiendo que claves de API (`gsk_...`, `AIza...`) se impriman accidentalmente en logs.

### 6.10 Servicio de Google Calendar (`app/services/google_calendar.py`)
- **Propósito:** Integración con Google Calendar API v3 y gestión del flujo OAuth2.
- **Características clave:**
  - Alcance (Scope): `https://www.googleapis.com/auth/calendar.events`.
  - `get_authorization_url()`: Configura `Flow` solicitando `access_type="offline"`, `include_granted_scopes="true"` y forzando `prompt="consent"` para asegurar que Google entregue siempre un `refresh_token`.
  - `exchange_code_for_token(code, state)`: Canjea el código devuelto por Google por las credenciales OAuth2.
  - `_build_service()`: Instancia el recurso `build("calendar", "v3", credentials=credentials)`.
  - `_build_event_body(task)`: Construye la carga útil del evento con título `[{NombreProyecto}] {TituloTarea}`, descripción enriquecida (estado, prioridad, checklist de subtareas) y fecha/hora. Si la hora es 00:00, lo configura como evento de día completo (`start={"date": ...}`); de lo contrario, define inicio y fin con duración de 1 hora y zona horaria `America/Santiago`.
  - `sync_task_event(task)`: Si la tarea ya posee `google_event_id`, invoca `events().update()`; si no existe o devuelve error 404, invoca `events().insert()`. Retorna el ID del evento de Google.
  - `delete_task_event(google_event_id)`: Elimina el evento del calendario de Google cuando la tarea es eliminada localmente.

### 6.11 Servicio legado Google Gemini (`app/services/gemini_service.py`)
- **Propósito:** Servicio alternativo de IA conservado para retrocompatibilidad, basado en `google.generativeai` y el modelo `gemini-1.5-flash`.
- **Estructura:** Implementa exactamente la misma interfaz de contexto y parseo de acciones que `groq_service.py`, lo que permite intercambiar el proveedor de IA con mínimo esfuerzo si se desea.

### 6.12 Módulo de inicialización de datos semilla (`app/seed.py`)
- **Propósito:** Poblado inicial e idempotente de la base de datos.
- **Comandos de ejecución:** `flask seed` o `python -m app.seed`.
- **Mecanismo de definición de credenciales iniciales (sin secretos en plano):**
  - La contraseña inicial del usuario semilla se establece en `app/seed.py` mediante la invocación `user.set_password(...)` con una clave fija de desarrollo/demostración (`app/seed.py:59`).
  - Dicho método (`app/models.py:46-49`) procesa inmediatamente el texto mediante `werkzeug.security.generate_password_hash(password, method="pbkdf2:sha256")`, por lo que en la base de datos solo se almacena el hash criptográfico con sal y nunca texto plano.
  - *Recomendación arquitectónica de seguridad:* Para entornos productivos se recomienda refactorizar `app/seed.py` para leer este valor desde una variable de entorno dedicada (ej. `SEED_USER_PASSWORD`) y no mantener cadenas estáticas en el repositorio.
- **Datos inicializados:**
  - Usuaria: Marcia Guzmán (`marcia@gestorpepito.cl` / `[contraseña inicial definida en seed]` / tema `emprendedora`).
  - Proyectos:
    1. *El Rinconcito de Emiliano* (`#F59E0B`, ícono `UtensilsCrossed` / `bi-cup-hot-fill`).
    2. *Tierra de Bichos* (`#10B981`, ícono `Sprout` / `bi-flower1`).
    3. *Gigantos Juegos* (`#6366F1`, ícono `PartyPopper` / `bi-balloon-fill`).

---

## 7. CATÁLOGO EXHAUSTIVO DE FUNCIONALIDADES

| ID | Funcionalidad | Descripción | Rol / Permiso | Precondiciones | Resultado Esperado | Casos Límite / Validaciones | Archivos Involucrados | Estado |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **FN-01** | Inicio de sesión | Autenticación con email y contraseña | Público | Usuario registrado | Sesión iniciada, cookie firmada, redirección a Dashboard | Contraseña incorrecta o email inexistente muestra flash `danger`. Redirección segura valida `next.startswith('/')`. | `app/blueprints/auth.py`<br>`app/models.py`<br>`login.html` | Completa |
| **FN-02** | Registro de usuario | Creación de nueva cuenta | Público | Ninguna | Nuevo usuario creado con tema `emprendedora` y sesión iniciada | Contraseña < 6 caracteres rechazada. Email duplicado rechazado. | `app/blueprints/auth.py`<br>`app/models.py`<br>`register.html` | Completa |
| **FN-03** | Cierre de sesión | Destrucción de la sesión activa | Autenticado | Sesión activa | Sesión cerrada, redirección a `/auth/login` | Intento sin sesión activa redirige con aviso de Flask-Login. | `app/blueprints/auth.py` | Completa |
| **FN-04** | Dashboard con métricas | Visualización de resumen de tareas y proyectos | Autenticado | Sesión activa | Tarjetas con conteo exacto de pendientes, en curso, urgentes y completadas | Con 0 tareas muestra ceros limpios sin errores de consulta. | `app/blueprints/dashboard.py`<br>`dashboard/index.html` | Completa |
| **FN-05** | Lista de proyectos | Visualización de emprendimientos con métricas | Autenticado | Sesión activa | Tarjetas con color, ícono, pendientes y total de tareas | Proyectos globales (`user_id IS NULL`) visibles para todos. | `app/blueprints/projects.py`<br>`projects/index.html` | Completa |
| **FN-06** | Crear emprendimiento | Alta de nuevo negocio con color e ícono | Autenticado | Sesión activa | Proyecto registrado en BD y visible en menús | Color debe ser hexadecimal válido (`#RRGGBB`). Slug autogenerado debe ser único. | `app/blueprints/projects.py`<br>`projects/form.html` | Completa |
| **FN-07** | Editar emprendimiento | Modificación de nombre, color, ícono y slug | Autenticado | Dueño del proyecto | Datos actualizados en BD y reflejados de inmediato | Slug único ignorando el ID del proyecto que se está editando. | `app/blueprints/projects.py`<br>`projects/form.html` | Completa |
| **FN-08** | Borrado seguro de proyectos | Eliminación controlada de un emprendimiento | Autenticado | Dueño del proyecto | Proyecto eliminado de la base de datos | **Bloqueo estricto:** Si `project.tasks.count() > 0`, se prohíbe el borrado y se emite flash `danger`. | `app/blueprints/projects.py` | Completa |
| **FN-09** | Listar y filtrar tareas | Listado con filtros por proyecto y estado | Autenticado | Sesión activa | Tareas ordenadas mostrando badges, fechas y subtareas | Filtros inválidos en query string se descartan sin provocar excepción. | `app/blueprints/tasks.py`<br>`tasks/index.html` | Completa |
| **FN-10** | Crear tarea con subtareas | Registro de tarea con checklist dinámico | Autenticado | Al menos un proyecto creado | Tarea guardada con subtareas ordenadas por `sort_order` | Fecha con formato inválido emite flash de advertencia. Subtareas vacías se omiten. Sincroniza Google si aplica. | `app/blueprints/tasks.py`<br>`tasks/form.html`<br>`app.js` | Completa |
| **FN-11** | Editar tarea y subtareas | Actualización completa de tarea y pasos | Autenticado | Dueño de la tarea | Tarea y subtareas sincronizadas en BD | Si se quita fecha, se intenta borrar evento de Google Calendar. | `app/blueprints/tasks.py`<br>`tasks/form.html` | Completa |
| **FN-12** | Toggle subtarea (AJAX) | Marcar o desmarcar paso de checklist | Autenticado | Dueño de la tarea | Estado actualizado, barra y porcentajes sincronizados vía JSON | Si falla JavaScript, degrada a POST tradicional con redirección de página. | `app/blueprints/tasks.py`<br>`app.js` | Completa |
| **FN-13** | Agregar subtarea rápida | Añadir paso al checklist desde tarjeta/modal | Autenticado | Dueño de la tarea | Subtarea añadida al final con nuevo `sort_order` | Título vacío rechazado con error 400 en JSON o flash en web. | `app/blueprints/tasks.py` | Completa |
| **FN-14** | Cambio rápido de estado | Marcar tarea como completada o pendiente | Autenticado | Dueño de la tarea | Estado cambiado en BD con un solo clic | Alterna automáticamente entre pendiente y completada si no se especifica estado. | `app/blueprints/tasks.py` | Completa |
| **FN-15** | Eliminar tarea | Borrado de tarea y subtareas (cascade) | Autenticado | Dueño de la tarea | Registro eliminado de BD y evento removido de Google | Si falla la API de Google, la tarea local se elimina de todos modos sin bloquear. | `app/blueprints/tasks.py` | Completa |
| **FN-16** | Chat con Pepito IA | Conversación con contexto real del negocio | Autenticado | Sesión activa | Respuesta contextualizada en español generada por Groq | Si falta `GROQ_API_KEY`, muestra aviso amigable sin colapsar. | `app/blueprints/chat.py`<br>`groq_service.py`<br>`chat/index.html` | Completa |
| **FN-17** | Creación conversacional | Crear tareas desde el chat mediante IA | Autenticado | Sesión activa | Tarea creada en BD a partir del bloque `task_action` | Si el modelo no identifica proyecto válido, reporta error legible en el chat. | `app/services/groq_service.py`<br>`app/blueprints/chat.py` | Completa |
| **FN-18** | Renombrar conversación | Edición de título de hilo de chat | Autenticado | Dueño del hilo | Título actualizado en base de datos (máx. 120 caracteres) | Título en blanco rechazado. Espacios en blanco normalizados. | `app/blueprints/chat.py` | Completa |
| **FN-19** | Eliminar conversación | Borrado de hilo de chat y sus mensajes | Autenticado | Dueño del hilo | Registros eliminados de BD y redirección a vista limpia | Redirige correctamente si se elimina la conversación activa. | `app/blueprints/chat.py` | Completa |
| **FN-20** | Cuadrícula de calendario | Vista mensual de compromisos con due_date | Autenticado | Sesión activa | Matriz de semanas con badges coloreados por negocio | Navegación entre años y meses asegurada dentro del rango 2000-2100. | `app/blueprints/calendar_bp.py`<br>`calendar/index.html` | Completa |
| **FN-21** | Filtro de calendario | Píldoras para aislar tareas por negocio | Autenticado | Sesión activa | Cuadrícula y lista mensual muestran solo el negocio elegido | Filtro preservado al avanzar o retroceder de mes. | `app/blueprints/calendar_bp.py` | Completa |
| **FN-22** | Conectar Google Calendar | Flujo OAuth2 offline para Google Calendar | Autenticado | Credenciales Google en `.env` | `refresh_token` guardado en usuario; estado "Conectado" | Si usuario cancela en Google, se captura error y se emite flash informativo. | `app/blueprints/calendar_bp.py`<br>`google_calendar.py` | Completa |
| **FN-23** | Desconectar Calendar | Desvinculación de cuenta de Google | Autenticado | Sesión activa | `google_refresh_token` establecido en `NULL` | No afecta las tareas locales existentes ni borra eventos en Google. | `app/blueprints/calendar_bp.py` | Completa |
| **FN-24** | Sincronización manual | Sincronizar todas las tareas con fecha | Autenticado | Google conectado | Eventos creados/actualizados en Google Calendar | Informa resumen exacto de tareas exitosas y tareas con error. | `app/blueprints/calendar_bp.py` | Completa |
| **FN-25** | Selector de 5 temas | Personalización de la paleta visual de la app | Autenticado | Sesión activa | Tema guardado en BD e inyectado en `data-theme` | Solo permite temas del catálogo (`default, ocean, forest, sunset, emprendedora`). | `app/blueprints/settings.py`<br>`settings/index.html` | Completa |
| **FN-26** | Subida y persistencia de avatar | Actualización de foto de perfil (máx. 2 MB) persistida en BD | Autenticado | Sesión activa | Imagen guardada en BD como Data URI Base64 (`data:image/<tipo>;base64,...`) y servida en UI | Valida extensiones (`png, jpg, jpeg, webp`). Columna `LONGTEXT` previene pérdidas en Render. | `app/blueprints/settings.py` | Completa |
| **FN-27** | Quitar avatar (iniciales) | Restablecimiento de iniciales de usuario | Autenticado | Avatar configurado | `avatar_url = NULL` en BD y limpieza de disco si aplicaba | Muestra iniciales mayúsculas (ej. "MG") en sidebar y ajustes. | `app/blueprints/settings.py` | Completa |
| **FN-28** | Actualizar perfil y clave | Edición de nombre, correo y contraseña | Autenticado | Sesión activa | Datos actualizados en BD | Verifica correo único. Valida contraseña actual antes de actualizar. | `app/blueprints/settings.py` | Completa |

---

## 8. FLUJOS DE USUARIO PASO A PASO

### 8.1 Flujo de inicio de sesión y recuperación de entorno
1. La usuaria accede a la URL base de la aplicación (ej. `http://localhost:5000/`).
2. Al no poseer sesión activa, el sistema la redirige automáticamente a `/auth/login`.
3. Ingresa su correo electrónico (`marcia@gestorpepito.cl`) y la contraseña inicial provista por el administrador (configurada en el seed).
4. Opcionalmente marca la casilla *"Mantener mi sesión iniciada"*.
5. Presiona el botón *"Ingresar al Panel"*.
6. El sistema valida las credenciales y la redirige al Dashboard (`/`), mostrando un mensaje de bienvenida personalizado: *"¡Bienvenida de vuelta, Marcia Guzmán!"*.
7. La interfaz se renderiza automáticamente aplicando el tema cromático guardado en su perfil (por defecto, la paleta violeta/magenta `emprendedora`).

### 8.2 Flujo de gestión de emprendimientos
1. En la barra lateral, hace clic en el enlace *"Proyectos"*.
2. El sistema presenta la pantalla *"Mis Emprendimientos"*, donde se listan las tarjetas de sus tres negocios con su color distintivo, ícono y conteo de tareas pendientes.
3. Para crear uno nuevo, presiona *"Nuevo Emprendimiento"*.
4. Ingresa el nombre (ej. *"Taller de Repostería"*).
5. Selecciona el color mediante el selector nativo o escribiendo el código hexadecimal (ej. `#F59E0B`).
6. Elige un ícono desde la grilla interactiva de 24 opciones (ej. *"Repostería"* `bi-cake2-fill`). La insignia de vista previa se actualiza inmediatamente mostrando cómo lucirá.
7. Opcionalmente redacta una descripción y presiona *"Crear Emprendimiento"*.
8. Para eliminar un emprendimiento, presiona el ícono de papelera en la tarjeta. Si el negocio tiene tareas pendientes o completadas, el sistema deshabilita el botón con un candado explicativo; si se fuerza la petición, el backend rechaza la acción protegiendo la información.

### 8.3 Flujo de gestión de tareas con subtareas dinámicas
1. Desde la barra lateral o el botón de acción rápida del Dashboard, hace clic en *"Nueva Tarea"*.
2. Escribe el título de la tarea (ej. *"Preparar pedido de mesa dulce para cumpleaños"*).
3. Selecciona el emprendimiento responsable en el menú desplegable (ej. *"El Rinconcito de Emiliano"`).
4. Asigna la prioridad (*Urgente, Alta, Media o Baja*) y el estado inicial (*Pendiente*).
5. Define la fecha y hora límite en el selector de fecha (ej. `2026-11-28 15:00`).
6. En la sección *"Subtareas / Checklist"*, hace clic en *"Agregar subtarea"*. Escribe:
   - Paso 1: *"Comprar almendras y chocolate cobertura"*
   - Presiona Enter y automáticamente se crea el Paso 2: *"Hornear bases de tartaletas"*
   - Agrega Paso 3: *"Decorar y empaquetar"*
7. Si necesita cambiar el orden de preparación, presiona las flechas arriba/abajo de cada fila.
8. Presiona *"Guardar Tarea"*.
9. La tarea aparece listada en `/tasks/`. Directamente desde la tarjeta de la tarea, Marcia puede marcar el checkbox del Paso 1 cuando compre los insumos. La barra de progreso avanza al 33% instantáneamente vía AJAX sin recargar la página.

### 8.4 Flujo interactivo con el asistente "Pepito IA" y creación conversacional
1. Marcia hace clic en *"Asistente"* en la barra lateral.
2. Si es su primera consulta, observa sugerencias interactivas (*chips*) como: *"¿Qué tengo urgente hoy?"* o *"¿Qué tengo pendiente en mis emprendimientos?"*.
3. Hace clic en un chip o escribe en la barra inferior: *"Pepito, anota una tarea urgente en Gigantos Juegos para revisar turbinas de inflables este viernes a las 11:00"*.
4. Presiona *"Enviar"*. El botón cambia temporalmente a *"Pensando..."*.
5. Pepito IA analiza la instrucción basándose en la fecha actual del sistema, calcula la fecha del próximo viernes, identifica el ID del proyecto *Gigantos Juegos*, persiste la nueva tarea en la base de datos MySQL y la sincroniza con Google Calendar.
6. El asistente responde confirmando la acción de manera cálida:
   > *"¡Listo, Marcia! He creado la tarea en Gigantos Juegos con prioridad urgente para este viernes a las 11:00 hrs.*
   > 
   > *✅ Tarea creada: «Revisar turbinas de inflables» — Emprendimiento: Gigantos Juegos (Prioridad: Urgente · Vence: 27/11/2026 11:00 · Sincronizada con Google Calendar 📅)"*
7. La tarea queda disponible de inmediato en el Dashboard y en la sección de Tareas.

### 8.5 Flujo de visualización de calendario y sincronización con Google Calendar
1. Marcia hace clic en *"Calendario"* en el menú principal.
2. Observa la cuadrícula del mes en curso con los días organizados de lunes a domingo. Las tareas programadas aparecen en su respectivo día con una etiqueta con el color e ícono de su negocio.
3. Para enfocar su atención únicamente en *Tierra de Bichos*, hace clic en la píldora verde de ese emprendimiento. El calendario y la lista mensual inferior se filtran mostrando exclusivamente los compromisos de ese negocio.
4. Para conectar su agenda de Google, observa la barra superior de estado: *"Google Calendar: No vinculado"*. Presiona *"Conectar con Google"*.
5. Google solicita autorización para gestionar eventos en su calendario. Marcia acepta.
6. Es redirigida de regreso a Gestor Pepito, donde el badge cambia a verde: *"Google Calendar: Conectado"*.
7. Presiona *"Sincronizar ahora"*. Todas sus tareas pendientes con fecha límite se crean automáticamente como eventos en su Google Calendar personal.

### 8.6 Flujo de personalización visual (temas de color y avatar)
1. Hace clic en *"Ajustes"* en el menú de navegación.
2. En la sección *"Tema Visual de la Aplicación"*, explora las muestras de color de los 5 temas: *Corporativo (Default), Océano, Bosque, Atardecer y Emprendedora*.
3. Hace clic en *Bosque (Forest)* y presiona *"Guardar Tema"*. Inmediatamente toda la barra lateral adopta un tono verde bosque profundo (`#06281E`) con acentos esmeralda (`#059669`).
4. En la sección *"Foto de Perfil (Avatar)"*, presiona *"Seleccionar archivo"*, elige una fotografía suya en formato JPG (de 1.2 MB) y hace clic en *"Actualizar Avatar"*.
5. La página se recarga confirmando el cambio: su fotografía reemplaza las iniciales "MG" en la barra lateral superior fija y en la vista de ajustes.

---

## 9. INTERFAZ DE USUARIO Y PANTALLAS

### 9.1 Layout base y navegación (Desktop y Mobile Offcanvas)
- **Archivo plantilla:** `app/templates/base.html`
- **Atributo raíz dinámico:** `<html lang="es" data-theme="{{ current_user.theme }}">`
- **Barra superior móvil (`.mobile-topbar`):** Visible solo en pantallas `< 992px` (`d-lg-none`). Contiene el isotipo del cohete, el nombre "Gestor Pepito" y un botón hamburguesa para desplegar el menú.
- **Barra lateral izquierda (`.app-sidebar`):**
  - Ancho fijo de `280px` en escritorio; componente `offcanvas-lg offcanvas-start` en móviles.
  - Fondo oscuro con alto contraste (`var(--sidebar-bg)`).
  - Encabezado con marca y subtítulo *"Proyecto A+S · CFT Maule"*.
  - Tarjeta de usuario (`.user-profile-box`) con avatar circular (imagen o iniciales), nombre y correo.
  - Menú de 6 ítems con ícono y texto: *Dashboard, Tareas, Proyectos, Asistente, Calendario, Ajustes*. El ítem activo se resalta con fondo translúcido y borde acentuado.
  - Pie con indicador del tema activo y botón de *Cerrar sesión*.
- **Área principal (`.app-main`):** Margen y padding fluido (`p-3 p-md-4 p-xl-5`), con renderizado automático de mensajes flash (`.alert alert-{category}`) descartables.

### 9.2 Pantalla de Inicio de Sesión (`/auth/login`)
- **Archivo:** `app/templates/auth/login.html`
- **Elementos:** Tarjeta centralizada con sombra profunda, badge de cohete, campos de correo electrónico y contraseña con íconos integrados en el `input-group`, casilla *Recordarme* (`remember`), botón principal de acceso y enlace al registro.
- **Mensajes:** Flash de alerta ante credenciales inválidas o campos vacíos.

### 9.3 Pantalla de Registro (`/auth/register`)
- **Archivo:** `app/templates/auth/register.html`
- **Elementos:** Tarjeta centrada con campos de nombre completo, correo electrónico y contraseña (mínimo 6 caracteres).

### 9.4 Pantalla de Dashboard (`/`)
- **Archivo:** `app/templates/dashboard/index.html`
- **Elementos:**
  1. Saludo personalizado con el nombre de Marcia y botones de acción rápida (*Nueva Tarea* y *Nuevo Emprendimiento*).
  2. Grilla de 4 tarjetas de métricas: *Tareas Pendientes*, *En Progreso*, *Urgentes / Vencen Hoy* y *Completadas*.
  3. Sección *Mis Emprendimientos*: Tarjetas compactas por negocio con borde izquierdo coloreado según su código hexadecimal, badge con ícono real, descripción corta, conteo de pendientes y botón directo para ver sus tareas filtradas.
  4. Sección *Próximas Tareas Prioritarias*: Listado de hasta 6 tareas con botón circular de marcado rápido como completada, badge de emprendimiento, nivel de prioridad y fecha de vencimiento.

### 9.5 Pantalla de Mis Emprendimientos (`/projects/`)
- **Archivo:** `app/templates/projects/index.html`
- **Elementos:** Encabezado con botón *Nuevo Emprendimiento*. Grilla de tarjetas donde cada tarjeta tiene borde superior con el color del negocio, ícono vectorial de 44x44 px, slug técnico, descripción, resumen de tareas activas vs. totales, botón para ver tareas, botón de creación rápida en ese proyecto, botón de edición y botón de eliminación (este último bloqueado con candado si tiene tareas asociadas).

### 9.6 Pantalla de Formulario de Emprendimiento (`/projects/create`, `/projects/<id>/edit`)
- **Archivo:** `app/templates/projects/form.html`
- **Elementos:**
  - Campo de texto para nombre del negocio.
  - Selector dual de color: selector cromático nativo HTML5 (`input type="color"`) sincronizado bidireccionalmente en tiempo real con un campo de texto hexadecimal.
  - Campo de slug (opcional).
  - Insignia de vista previa en vivo que renderiza el ícono y color seleccionados simultáneamente.
  - Grilla interactiva de 24 botones con íconos de Bootstrap Icons y etiquetas semánticas en español.
  - Área de texto para descripción y botones de cancelar/guardar.

### 9.7 Pantalla de Gestión de Tareas (`/tasks/`)
- **Archivo:** `app/templates/tasks/index.html`
- **Elementos:**
  - Barra superior de filtros: desplegable de emprendimiento, desplegable de estado, botón *Filtrar* y botón para limpiar filtros.
  - Lista vertical de tareas en tarjetas con borde izquierdo según el color del negocio.
  - Cada tarjeta presenta: botón circular de estado rápido, título (tachado si está completada), badges de proyecto, prioridad y estado, badge de progreso de subtareas (`X/Y completadas`), fecha límite y menú desplegable de acciones (*Editar, Eliminar*).
  - Checklist desplegado directamente en la tarjeta cuando la tarea tiene subtareas, permitiendo marcar pasos con checkboxes interactivos.
  - Modal individual de detalle por cada tarea con el checklist completo y formulario rápido para añadir nuevas subtareas.

### 9.8 Pantalla de Formulario de Tarea y Checklist (`/tasks/create`, `/tasks/<id>/edit`)
- **Archivo:** `app/templates/tasks/form.html`
- **Elementos:**
  - Título de la tarea.
  - Menú de selección de emprendimiento (con nombre y color).
  - Fila de 3 columnas para *Prioridad*, *Estado* y *Fecha límite* (`datetime-local`).
  - Área de texto para descripción o notas.
  - Contenedor dinámico de subtareas con botón *"Agregar subtarea"*. Cada fila de subtarea incluye badge de orden (`#1`, `#2`), checkbox de completitud, campo de texto del paso, botones para subir/bajar posición y botón de eliminar paso.

### 9.9 Pantalla del Asistente Pepito IA (`/chat/`)
- **Archivo:** `app/templates/chat/index.html`
- **Elementos:**
  - Banner de advertencia si `GROQ_API_KEY` no está configurada.
  - Columna lateral izquierda (desktop) con botón *Nueva conversación*, lista de conversaciones anteriores con fecha, botón modal de renombrado y botón de eliminación, además de resumen de los emprendimientos en contexto.
  - Panel central de chat con cabecera de la conversación activa, área de mensajes con scroll automático hacia el final, burbujas diferenciadas para usuario (derecha, azul) y asistente (izquierda, gris con avatar de robot).
  - Estado vacío cuando no hay mensajes, que presenta sugerencias interactivas (*chips*) que cargan el texto de ejemplo en el input al hacer clic.
  - Barra de entrada fija inferior con campo de texto redondeado y botón *Enviar* con estado de carga (*"Pensando..."*).

### 9.10 Pantalla de Calendario y Agenda (`/calendar/`)
- **Archivo:** `app/templates/calendar/index.html`
- **Elementos:**
  - Tarjeta de integración con Google Calendar: muestra badge de estado (*Conectado / No vinculado / Sin configurar*), botón para conectar vía OAuth2, desconectar o forzar sincronización manual.
  - Barra de filtro rápido por emprendimiento con botones tipo píldora (*Todos* y una por cada negocio con su color oficial).
  - Barra de navegación mensual con botones *Anterior*, *Hoy*, *Siguiente*, título grande con mes y año en español (ej. *"Noviembre 2026"*), y badge con el conteo de tareas programadas en el mes.
  - Cuadrícula de calendario de 7 columnas (Lunes a Domingo): cada celda muestra el número del día, resalta el día actual con fondo distintivo, atenúa los días de meses adyacentes y lista las tareas programadas con badge coloreado, hora y título recortado.
  - Listado inferior cronológico de las tareas del mes seleccionado.

### 9.11 Pantalla de Ajustes y Personalización (`/settings/`)
- **Archivo:** `app/templates/settings/index.html`
- **Elementos:**
  1. *Selector de Tema Visual:* Grilla interactiva con tarjetas de los 5 temas. Cada tarjeta muestra una maqueta visual en miniatura con los colores reales de sidebar, acento y fondo, descripción del tema y badge de tema activo.
  2. *Foto de Perfil (Avatar):* Vista previa circular del avatar actual o iniciales, formulario de subida de archivo con validación de extensión y tamaño (máx. 2 MB) en el cliente y botón para eliminar avatar actual y volver a iniciales.
  3. *Datos del Perfil:* Campos para actualizar nombre completo y correo electrónico.
  4. *Seguridad:* Formulario de cambio de contraseña con campos para contraseña actual, nueva contraseña y confirmación.

---

## 10. MODELO DE DATOS Y BASE DE DATOS

### 10.1 Diccionario de datos de tablas y campos

#### Tabla `users` (Modelo `User`)
Representa a los usuarios del sistema (en la práctica comunitaria, la socia Marcia Guzmán).

| Campo | Tipo SQL | Nulo | Por Defecto | Restricciones / Claves | Descripción |
| :--- | :--- | :---: | :---: | :--- | :--- |
| `id` | `INTEGER` | NO | Auto-incremental | Primary Key | Identificador único del usuario |
| `email` | `VARCHAR(120)` | NO | Ninguno | Unique, Index (`ix_users_email`) | Correo electrónico de acceso |
| `password_hash` | `VARCHAR(255)` | NO | Ninguno | Ninguna | Hash seguro de contraseña (`pbkdf2:sha256`) |
| `full_name` | `VARCHAR(120)` | NO | Ninguno | Ninguna | Nombre y apellido del usuario |
| `avatar_url` | `TEXT` / `LONGTEXT` | SÍ | `NULL` | Ninguna | Data URI Base64 (`data:image/<tipo>;base64,...`) persistente en BD o ruta previa |
| `theme` | `VARCHAR(50)` | NO | `'default'` | Ninguna | Tema visual activo (`default, ocean, forest, sunset, emprendedora`) |
| `google_refresh_token` | `TEXT` | SÍ | `NULL` | Ninguna | Token OAuth2 de actualización para Google Calendar |
| `created_at` | `DATETIME` | NO | `utc_now` | Ninguna | Fecha y hora UTC de registro |
| `updated_at` | `DATETIME` | NO | `utc_now` | `onupdate=utc_now` | Fecha y hora UTC de última actualización |

#### Tabla `projects` (Modelo `Project`)
Representa un negocio o emprendimiento.

| Campo | Tipo SQL | Nulo | Por Defecto | Restricciones / Claves | Descripción |
| :--- | :--- | :---: | :---: | :--- | :--- |
| `id` | `INTEGER` | NO | Auto-incremental | Primary Key | Identificador único del proyecto |
| `name` | `VARCHAR(120)` | NO | Ninguno | Ninguna | Nombre del emprendimiento |
| `slug` | `VARCHAR(120)` | NO | Ninguno | Unique, Index (`ix_projects_slug`) | Identificador textual en minúsculas |
| `color` | `VARCHAR(7)` | NO | `'#6366F1'` | Formato `#RRGGBB` | Color hexadecimal identificatorio |
| `icon` | `VARCHAR(50)` | NO | `'bi-briefcase'` | Clase Bootstrap Icon | Ícono representativo |
| `description` | `TEXT` | SÍ | `NULL` | Ninguna | Descripción o giro del emprendimiento |
| `user_id` | `INTEGER` | SÍ | `NULL` | Foreign Key (`users.id`) | Propietario del proyecto (NULL = Global) |
| `created_at` | `DATETIME` | NO | `utc_now` | Ninguna | Fecha y hora UTC de creación |
| `updated_at` | `DATETIME` | NO | `utc_now` | `onupdate=utc_now` | Fecha y hora UTC de última modificación |

#### Tabla `tasks` (Modelo `Task`)
Representa una tarea o compromiso asignado a un negocio.

| Campo | Tipo SQL | Nulo | Por Defecto | Restricciones / Claves | Descripción |
| :--- | :--- | :---: | :---: | :--- | :--- |
| `id` | `INTEGER` | NO | Auto-incremental | Primary Key | Identificador único de la tarea |
| `project_id` | `INTEGER` | NO | Ninguno | Foreign Key (`projects.id`) | Emprendimiento al que pertenece |
| `user_id` | `INTEGER` | NO | Ninguno | Foreign Key (`users.id`) | Usuario asignado/creador |
| `title` | `VARCHAR(200)` | NO | Ninguno | Ninguna | Título descriptivo de la tarea |
| `description` | `TEXT` | SÍ | `NULL` | Ninguna | Notas o detalles adicionales |
| `priority` | `VARCHAR(20)` | NO | `'media'` | `baja, media, alta, urgente` | Nivel de urgencia operativa |
| `status` | `VARCHAR(20)` | NO | `'pendiente'` | `pendiente, en_progreso, completada` | Estado operativo actual |
| `due_date` | `DATETIME` | SÍ | `NULL` | Ninguna | Fecha y hora límite de vencimiento |
| `google_event_id` | `VARCHAR(255)` | SÍ | `NULL` | Ninguna | Identificador del evento en Google Calendar |
| `sync_pending` | `BOOLEAN` | NO | `0` (`False`) | Ninguna | Marca si hubo error de sincronización pendiente |
| `created_at` | `DATETIME` | NO | `utc_now` | Ninguna | Fecha y hora UTC de creación |
| `updated_at` | `DATETIME` | NO | `utc_now` | `onupdate=utc_now` | Fecha y hora UTC de última modificación |

#### Tabla `subtasks` (Modelo `Subtask`)
Representa un paso o ítem de checklist dentro de una tarea principal.

| Campo | Tipo SQL | Nulo | Por Defecto | Restricciones / Claves | Descripción |
| :--- | :--- | :---: | :---: | :--- | :--- |
| `id` | `INTEGER` | NO | Auto-incremental | Primary Key | Identificador único de la subtarea |
| `task_id` | `INTEGER` | NO | Ninguno | Foreign Key (`tasks.id`) | Tarea madre asociada |
| `title` | `VARCHAR(200)` | NO | Ninguno | Ninguna | Texto descriptivo del paso |
| `is_completed` | `BOOLEAN` | NO | `0` (`False`) | Ninguna | Estado del checklist (completado o no) |
| `sort_order` | `INTEGER` | NO | `0` | Ninguna | Posición ordinal en el checklist (0, 1, 2...) |
| `created_at` | `DATETIME` | NO | `utc_now` | Ninguna | Fecha y hora UTC de creación |
| `updated_at` | `DATETIME` | NO | `utc_now` | `onupdate=utc_now` | Fecha y hora UTC de actualización |

#### Tabla `chat_conversations` (Modelo `ChatConversation`)
Agrupa un hilo de mensajes intercambiados con Pepito IA.

| Campo | Tipo SQL | Nulo | Por Defecto | Restricciones / Claves | Descripción |
| :--- | :--- | :---: | :---: | :--- | :--- |
| `id` | `INTEGER` | NO | Auto-incremental | Primary Key | Identificador único de la conversación |
| `user_id` | `INTEGER` | NO | Ninguno | Foreign Key (`users.id`) | Usuario dueño de la conversación |
| `title` | `VARCHAR(200)` | NO | `'Nueva conversación'` | Ninguna | Título visible en el historial lateral |
| `created_at` | `DATETIME` | NO | `utc_now` | Ninguna | Fecha y hora UTC de inicio |
| `updated_at` | `DATETIME` | NO | `utc_now` | `onupdate=utc_now` | Fecha y hora UTC del último mensaje |

#### Tabla `chat_messages` (Modelo `ChatMessage`)
Almacena cada mensaje individual enviado por el usuario o respondido por el asistente.

| Campo | Tipo SQL | Nulo | Por Defecto | Restricciones / Claves | Descripción |
| :--- | :--- | :---: | :---: | :--- | :--- |
| `id` | `INTEGER` | NO | Auto-incremental | Primary Key | Identificador único del mensaje |
| `conversation_id` | `INTEGER` | NO | Ninguno | Foreign Key (`chat_conversations.id`) | Hilo de chat al que pertenece |
| `sender` | `VARCHAR(20)` | NO | `'user'` | `user, assistant, system` | Emisor del mensaje |
| `content` | `TEXT` | NO | Ninguno | Ninguna | Contenido textual del mensaje |
| `created_at` | `DATETIME` | NO | `utc_now` | Ninguna | Fecha y hora UTC de emisión |

### 10.2 Relaciones, restricciones y reglas de integridad
- **`User` -> `Project`:** Relación 1 a N (`projects = db.relationship("Project", backref="owner", lazy="dynamic")`). `user_id` es anulable para admitir proyectos globales del sistema.
- **`User` -> `Task`:** Relación 1 a N con borrado en cascada (`cascade="all, delete-orphan"`).
- **`User` -> `ChatConversation`:** Relación 1 a N con borrado en cascada (`cascade="all, delete-orphan"`).
- **`Project` -> `Task`:** Relación 1 a N con borrado en cascada a nivel ORM. **Importante:** A nivel de aplicación, se aplica la regla de borrado seguro (`project.tasks.count() == 0`), impidiendo que el usuario elimine un proyecto que tenga tareas activas o archivadas.
- **`Task` -> `Subtask`:** Relación 1 a N con borrado en cascada (`cascade="all, delete-orphan"`), ordenada por `Subtask.sort_order.asc()`.
- **`ChatConversation` -> `ChatMessage`:** Relación 1 a N con borrado en cascada (`cascade="all, delete-orphan"`), ordenada cronológicamente por `ChatMessage.created_at.asc()`.

### 10.3 Diagrama Entidad-Relación (Mermaid)

```mermaid
erDiagram
    users ||--o{ projects : "posee (opcional)"
    users ||--o{ tasks : "gestiona"
    users ||--o{ chat_conversations : "inicia"
    projects ||--o{ tasks : "clasifica"
    tasks ||--o{ subtasks : "desglosa en"
    chat_conversations ||--o{ chat_messages : "contiene"

    users {
        int id PK
        string email UK "NOT NULL, ix_users_email"
        string password_hash "NOT NULL, pbkdf2:sha256"
        string full_name "NOT NULL"
        text avatar_url "NULLABLE, Data URI Base64 o URL"
        string theme "NOT NULL, default 'default'"
        text google_refresh_token "NULLABLE"
        datetime created_at "NOT NULL, UTC"
        datetime updated_at "NOT NULL, UTC"
    }

    projects {
        int id PK
        string name "NOT NULL"
        string slug UK "NOT NULL, ix_projects_slug"
        string color "NOT NULL, default '#6366F1'"
        string icon "NOT NULL, default 'bi-briefcase'"
        text description "NULLABLE"
        int user_id FK "NULLABLE -> users.id"
        datetime created_at "NOT NULL, UTC"
        datetime updated_at "NOT NULL, UTC"
    }

    tasks {
        int id PK
        int project_id FK "NOT NULL -> projects.id"
        int user_id FK "NOT NULL -> users.id"
        string title "NOT NULL"
        text description "NULLABLE"
        string priority "NOT NULL, baja|media|alta|urgente"
        string status "NOT NULL, pendiente|en_progreso|completada"
        datetime due_date "NULLABLE"
        string google_event_id "NULLABLE"
        boolean sync_pending "NOT NULL, default 0"
        datetime created_at "NOT NULL, UTC"
        datetime updated_at "NOT NULL, UTC"
    }

    subtasks {
        int id PK
        int task_id FK "NOT NULL -> tasks.id"
        string title "NOT NULL"
        boolean is_completed "NOT NULL, default 0"
        int sort_order "NOT NULL, default 0"
        datetime created_at "NOT NULL, UTC"
        datetime updated_at "NOT NULL, UTC"
    }

    chat_conversations {
        int id PK
        int user_id FK "NOT NULL -> users.id"
        string title "NOT NULL, default 'Nueva conversación'"
        datetime created_at "NOT NULL, UTC"
        datetime updated_at "NOT NULL, UTC"
    }

    chat_messages {
        int id PK
        int conversation_id FK "NOT NULL -> chat_conversations.id"
        string sender "NOT NULL, user|assistant|system"
        text content "NOT NULL"
        datetime created_at "NOT NULL, UTC"
    }
```

### 10.4 Migraciones con Flask-Migrate (Alembic) y Ajustes de Esquema en Producción
- **Directorio de migraciones:** `migrations/versions/`

#### 10.4.1 Historial de revisiones de Alembic
1. **Revisión `0001_inicial.py` (Revision ID: `0001_inicial`, Down Revision: `None`):**
   - **Propósito:** Creación del esquema relacional base completo (las 6 tablas: `users`, `projects`, `tasks`, `subtasks`, `chat_conversations`, `chat_messages`).
   - **Función `upgrade()`:** Crea las 6 tablas con tipos fuertemente tipados, claves primarias auto-incrementales, claves foráneas con reglas de integridad referencial y los índices únicos `ix_users_email` y `ix_projects_slug`.
   - **Función `downgrade()`:** Elimina las tablas en orden inverso respetando restricciones de clave foránea: `chat_messages` -> `chat_conversations` -> `subtasks` -> `tasks` -> `projects` -> `users`.
2. **Revisión `0002_avatar_data_url.py` (Revision ID: `0002_avatar_data_url`, Down Revision: `0001_inicial`):**
   - **Propósito:** Migración del almacenamiento de avatar desde rutas relativas de archivo a cadenas Data URI Base64 (`data:image/<tipo>;base64,...`) persistidas directamente en la base de datos.
   - **Función `upgrade()`:** Modifica la columna `avatar_url` de la tabla `users` mediante `batch_alter_table`, cambiando su tipo de `sa.String(length=255)` a `sa.Text().with_variant(mysql.LONGTEXT, "mysql")`.
   - **Función `downgrade()`:** Revierte la columna `avatar_url` a `sa.String(length=255)`.

#### 10.4.2 Ajuste DDL ejecutado en producción (TiDB Cloud Serverless)
Para alinear de forma inmediata el clúster productivo de TiDB Cloud con el modelo ORM sin reiniciar el historial de migraciones, se ejecutó directamente la siguiente sentencia DDL:
```sql
ALTER TABLE users MODIFY COLUMN avatar_url LONGTEXT NULL;
```

#### 10.4.3 Fundamento técnico de la decisión de ingeniería (LONGTEXT vs. Filesystem Efímero)
- **Problemática del entorno PaaS (Render):** En el nivel gratuito de Render, el sistema de archivos del contenedor es **efímero**. Cualquier reinicio por inactividad (*spin-down*), despliegue de nueva versión o migración de host destruye inmediatamente cualquier archivo almacenado en el disco local (`app/static/uploads/avatars/`), provocando que la usuaria pierda su foto de perfil.
- **Alternativa descartada (Object Storage externo):** Conectar servicios como Amazon S3 o Cloudflare R2 habría introducido dependencias de tarjetas de crédito, costos adicionales y mayor complejidad de configuración innecesaria para un solo usuario activo.
- **Solución implementada:** Convertir la imagen validada (PNG, JPG, JPEG, WEBP de hasta 2 MB) a formato Data URI Base64 directamente en el backend (`app/blueprints/settings.py`) y persistirla en la base de datos TiDB Cloud.
- **Dimensionamiento matemático de almacenamiento:**
  - Una imagen binaria en el límite permitido de 2 MB (2,097,152 bytes), al ser serializada en Base64 mediante el algoritmo $\lceil 4/3 \times n \rceil$, experimenta una sobrecarga del ~33%, resultando en una cadena de texto de **~2,796,203 caracteres**.
  - **Límites de tipos en MySQL/TiDB:**
    - `VARCHAR(255)`: Máximo 255 caracteres (inviable, truncamiento inmediato).
    - `TEXT` estándar: Límite estricto de $2^{16} - 1$ bytes = **65,535 bytes (~64 KB)**. Inviable para imágenes mayores a ~48 KB.
    - `MEDIUMTEXT`: Límite de $2^{24} - 1$ bytes = **16 MB**.
    - `LONGTEXT`: Límite de $2^{32} - 1$ bytes = **4 GB**.
  - **Conclusión:** La columna `avatar_url` requirió explícitamente el tipo de datos `LONGTEXT` en MySQL/TiDB (`db.Text().with_variant(mysql.LONGTEXT, "mysql")`), garantizando que cualquier imagen de hasta 2 MB se almacene íntegramente y se renderice en el cliente sin pérdida de información ni sobrepasar los límites de columna.

#### 10.4.4 Comandos de ejecución de migraciones
```bash
# Aplicar todas las migraciones pendientes en el entorno configurado:
flask db upgrade

# En caso de requerir revertir la última migración:
flask db downgrade
```

### 10.5 Datos semilla iniciales (`flask seed`)
- **Archivo:** `app/seed.py`
- **Idempotencia:** Verifica previamente si `User.query.filter_by(email="marcia@gestorpepito.cl").first()` existe; si no, lo inserta con la contraseña inicial de demostración hasheada con `pbkdf2:sha256`. Recorre la lista `INITIAL_PROJECTS` e inserta los 3 emprendimientos si sus slugs no existen.
- **Resultado:**
  - Usuaria: Marcia Guzmán
  - Proyectos: *El Rinconcito de Emiliano* (`#F59E0B`), *Tierra de Bichos* (`#10B981`) y *Gigantos Juegos* (`#6366F1`).

---

## 11. CATÁLOGO DE API Y ENDPOINTS HTTP

El sistema opera bajo un esquema REST tradicional complementado con endpoints AJAX JSON para interacciones fluidas. Todos los endpoints excepto `/auth/login` y `/auth/register` requieren sesión activa (`@login_required`).

### 11.1 Módulo `auth` (Prefijo: `/auth`)

#### `GET /auth/login`
- **Descripción:** Muestra el formulario de inicio de sesión. Si el usuario ya está autenticado, redirige al dashboard.
- **Autenticación:** Ninguna.
- **Respuesta:** HTML (`200 OK`) o Redirección 302 a `/`.

#### `POST /auth/login`
- **Descripción:** Procesa el inicio de sesión del usuario.
- **Parámetros Form Data:** `email` (str, req), `password` (str, req), `remember` (str "on", opc).
- **Respuesta:** Redirección 302 a `next_page` o `/` si es exitoso; re-render de `auth/login.html` con flash `warning`/`danger` ante error.

#### `GET /auth/register`
- **Descripción:** Muestra el formulario de registro.
- **Autenticación:** Ninguna.
- **Respuesta:** HTML (`200 OK`).

#### `POST /auth/register`
- **Descripción:** Crea un nuevo usuario en la base de datos.
- **Parámetros Form Data:** `full_name` (str, req), `email` (str, req), `password` (str, req, mín 6 caracteres).
- **Respuesta:** Redirección 302 a `/` con sesión iniciada o re-render ante error de validación.

#### `GET /auth/logout`
- **Descripción:** Cierra la sesión activa.
- **Autenticación:** Requerida (`@login_required`).
- **Respuesta:** Redirección 302 a `/auth/login`.

---

### 11.2 Módulo `dashboard` (Prefijo: `/`)

#### `GET /`
- **Descripción:** Vista principal del panel de control con métricas reales.
- **Autenticación:** Requerida.
- **Respuesta:** HTML (`200 OK`).

---

### 11.3 Módulo `projects` (Prefijo: `/projects`)

#### `GET /projects/`
- **Descripción:** Lista los emprendimientos con estadísticas de tareas.
- **Autenticación:** Requerida.
- **Respuesta:** HTML (`200 OK`).

#### `GET /projects/create`
- **Descripción:** Renderiza el formulario de creación de emprendimiento con el catálogo de 24 íconos y selector de color.
- **Autenticación:** Requerida.
- **Respuesta:** HTML (`200 OK`).

#### `POST /projects/create`
- **Descripción:** Crea un nuevo emprendimiento.
- **Parámetros Form Data:** `name` (str, req), `slug` (str, opc), `color` (hex `#RRGGBB`, req), `icon` (str `bi-*`, req), `description` (str, opc).
- **Respuesta:** Redirección 302 a `/projects/` ante éxito; re-render con flash ante error.

#### `GET /projects/<int:project_id>/edit`
- **Descripción:** Muestra el formulario de edición de un emprendimiento.
- **Autenticación:** Requerida.
- **Respuesta:** HTML (`200 OK`) o `404 Not Found` si no existe o no es accesible.

#### `POST /projects/<int:project_id>/edit`
- **Descripción:** Actualiza un emprendimiento existente validando unicidad de slug.
- **Parámetros Form Data:** Mismos que creación.
- **Respuesta:** Redirección 302 a `/projects/`.

#### `POST /projects/<int:project_id>/delete`
- **Descripción:** Elimina un proyecto aplicando la regla de borrado seguro.
- **Autenticación:** Requerida.
- **Respuesta:** Redirección 302 a `/projects/` con flash `info` (si se eliminó) o flash `danger` (si tenía tareas asociadas).

---

### 11.4 Módulo `tasks` (Prefijo: `/tasks`)

#### `GET /tasks/`
- **Descripción:** Lista las tareas con soporte de filtros por query string.
- **Parámetros Query:** `project_id` (int, opc), `status` (str `pendiente|en_progreso|completada`, opc).
- **Autenticación:** Requerida.
- **Respuesta:** HTML (`200 OK`).

#### `GET /tasks/create`
- **Descripción:** Formulario para registrar nueva tarea. Admite preseleccionar proyecto con `?project_id=X`.
- **Autenticación:** Requerida.
- **Respuesta:** HTML (`200 OK`) o Redirección 302 a `/projects/create` si no existen proyectos.

#### `POST /tasks/create`
- **Descripción:** Registra una nueva tarea con sus subtareas y sincronización con Google Calendar.
- **Parámetros Form Data:** `title` (str, req), `description` (str, opc), `project_id` (int, req), `priority` (str, def "media"), `status` (str, def "pendiente"), `due_date` (str datetime, opc), `subtask_title` (list str, opc), `subtask_completed` (list str, opc).
- **Respuesta:** Redirección 302 a `/tasks/`.

#### `GET /tasks/<int:task_id>/edit`
- **Descripción:** Formulario de edición de tarea con sus subtareas existentes.
- **Autenticación:** Requerida.
- **Respuesta:** HTML (`200 OK`) o `404 Not Found`.

#### `POST /tasks/<int:task_id>/edit`
- **Descripción:** Actualiza tarea y sincroniza subtareas y evento de Google Calendar.
- **Parámetros Form Data:** Mismos que creación + `subtask_id` (list str).
- **Respuesta:** Redirección 302 a `/tasks/`.

#### `POST /tasks/subtasks/<int:subtask_id>/toggle` (y `/tasks/<int:task_id>/subtasks/<int:subtask_id>/toggle`)
- **Descripción:** Alterna o define el estado completado de una subtarea. Soporta AJAX JSON y envíos tradicionales.
- **Cuerpo JSON (opcional):** `{"is_completed": true|false}`
- **Form Data (opcional):** `is_completed=1|0`, `next=URL`
- **Autenticación:** Requerida.
- **Respuesta JSON (cuando se solicita via AJAX o header Accept):**
  ```json
  {
    "ok": true,
    "subtask_id": 12,
    "task_id": 5,
    "is_completed": true,
    "completed_count": 2,
    "total_count": 3,
    "progress_percent": 67,
    "summary_text": "2/3 completadas"
  }
  ```
- **Respuesta Formulario:** Redirección 302 al `referrer` o `/tasks/`.

#### `POST /tasks/<int:task_id>/subtasks/add`
- **Descripción:** Añade rápidamente una subtarea al final del checklist de una tarea existente.
- **Parámetros (JSON o Form):** `title` (str, req).
- **Respuesta JSON:** `{"ok": true, "subtask": {"id": 15, "title": "...", "sort_order": 2, ...}, "progress_percent": 50, ...}` con código `200` o `{"ok": false, "error": "..."}` con código `400`.

#### `POST /tasks/<int:task_id>/status`
- **Descripción:** Cambia el estado de una tarea (o alterna entre pendiente/completada si no se especifica).
- **Parámetros Form Data:** `status` (str opc: `pendiente`, `en_progreso`, `completada`), `next` (str URL retorno opc).
- **Respuesta:** Redirección 302.

#### `POST /tasks/<int:task_id>/delete`
- **Descripción:** Elimina una tarea, sus subtareas y su evento en Google Calendar si aplica.
- **Parámetros Form Data:** `next` (str URL retorno opc).
- **Respuesta:** Redirección 302.

---

### 11.5 Módulo `chat` (Prefijo: `/chat`)

#### `GET /chat/`
- **Descripción:** Vista principal del asistente Pepito IA.
- **Parámetros Query:** `conversation_id` (int, opc).
- **Autenticación:** Requerida.
- **Respuesta:** HTML (`200 OK`).

#### `POST /chat/new`
- **Descripción:** Inicia una nueva conversación limpia.
- **Autenticación:** Requerida.
- **Respuesta:** Redirección 302 a `/chat/?conversation_id=<new_id>`.

#### `POST /chat/send`
- **Descripción:** Envía mensaje a Pepito IA, ejecuta inferencia en Groq y persiste tareas si se emitieron acciones.
- **Cuerpo JSON o Form Data:** `message` (str, req), `conversation_id` (int, opc).
- **Respuesta JSON (si se solicita con header AJAX):**
  ```json
  {
    "ok": true,
    "conversation_id": 8,
    "conversation_title": "Planificación semanal",
    "user_message": { "id": 42, "sender": "user", "content": "..." },
    "assistant_message": { "id": 43, "sender": "assistant", "content": "..." },
    "created_tasks": [
      {
        "id": 19,
        "title": "Comprar sustrato",
        "project_name": "Tierra de Bichos",
        "priority": "alta",
        "due_date": "28/11/2026",
        "google_synced": true
      }
    ],
    "error_code": null
  }
  ```
- **Respuesta Formulario:** Redirección 302 a `/chat/?conversation_id=X`.

#### `POST /chat/<int:conversation_id>/rename`
- **Descripción:** Renombra el título de una conversación.
- **Parámetros Form Data:** `title` (str, req, máx 120 chars), `active_conversation_id` (int, opc).
- **Respuesta:** Redirección 302 a `/chat/?conversation_id=X`.

#### `POST /chat/<int:conversation_id>/delete`
- **Descripción:** Elimina una conversación y sus mensajes asociados.
- **Parámetros Form Data:** `active_conversation_id` (int, opc).
- **Respuesta:** Redirección 302 a `/chat/`.

---

### 11.6 Módulo `calendar` (Prefijo: `/calendar`)

#### `GET /calendar/`
- **Descripción:** Muestra la cuadrícula mensual de tareas y la integración con Google Calendar.
- **Parámetros Query:** `year` (int, opc), `month` (int, opc), `project_id` (int, opc).
- **Autenticación:** Requerida.
- **Respuesta:** HTML (`200 OK`).

#### `GET /calendar/connect`
- **Descripción:** Inicia flujo de autorización OAuth2 con Google redirigiendo a su servidor.
- **Autenticación:** Requerida.
- **Respuesta:** Redirección 302 a `accounts.google.com`.

#### `GET /calendar/oauth/callback`
- **Descripción:** Callback de retorno de Google OAuth2. Canjea código por `refresh_token`.
- **Parámetros Query:** `code` (str), `state` (str), `error` (str opc).
- **Autenticación:** Requerida.
- **Respuesta:** Redirección 302 a `/calendar/`.

#### `GET /calendar/disconnect`
- **Descripción:** Desvincula la cuenta de Google Calendar (borra `google_refresh_token`).
- **Autenticación:** Requerida.
- **Respuesta:** Redirección 302 a `/calendar/`.

#### `GET|POST /calendar/sync`
- **Descripción:** Sincroniza todas las tareas pendientes con fecha hacia Google Calendar.
- **Autenticación:** Requerida.
- **Respuesta:** Redirección 302 a `/calendar/` con mensaje flash del resultado.

---

### 11.7 Módulo `settings` (Prefijo: `/settings`)

#### `GET /settings/`
- **Descripción:** Pantalla de configuración de perfil, contraseña, tema y avatar.
- **Autenticación:** Requerida.
- **Respuesta:** HTML (`200 OK`).

#### `POST /settings/profile`
- **Descripción:** Actualiza nombre completo y correo electrónico.
- **Parámetros Form Data:** `full_name` (str, req), `email` (str, req).
- **Respuesta:** Redirección 302 a `/settings/`.

#### `POST /settings/password`
- **Descripción:** Actualiza la contraseña previa verificación de la actual.
- **Parámetros Form Data:** `current_password` (str, req), `new_password` (str, req), `confirm_password` (str, req).
- **Respuesta:** Redirección 302 a `/settings/`.

#### `POST /settings/theme`
- **Descripción:** Cambia el tema visual del usuario.
- **Parámetros Form Data:** `theme` (str, req: `default|ocean|forest|sunset|emprendedora`).
- **Respuesta:** Redirección 302 a `/settings/`.

#### `POST /settings/avatar`
- **Descripción:** Sube una nueva imagen de perfil o restablece las iniciales.
- **Parámetros Form Data:** `action` (str: `upload` o `remove`), `avatar_file` (file upload multipart, máx 2 MB, png/jpg/jpeg/webp).
- **Respuesta:** Redirección 302 a `/settings/`.

---

## 12. LÓGICA DE NEGOCIO Y REGLAS OPERATIVAS

1. **Regla de Borrado Seguro de Proyectos (Anti-Cascade Deletion):**
   - Un emprendimiento no puede ser eliminado de la base de datos si tiene una o más tareas vinculadas (`project.tasks.count() > 0`).
   - El objetivo es evitar que la usuaria pierda accidentalmente registros históricos de clientes, pedidos o tareas finalizadas al presionar un botón por error.
   - Si se intenta eliminar un proyecto con tareas, la petición es abortada y se muestra un mensaje flash de advertencia solicitando eliminar o reasignar las tareas primero.
   *(Respaldo: `app/blueprints/projects.py` líneas 301-310)*.
2. **Priorización de Tareas:**
   - Valores permitidos estrictos: `baja`, `media`, `alta`, `urgente` (por defecto `media`).
   - En el Dashboard y contexto de IA, se aplica un orden de peso ponderado: Urgente (peso 0) > Alta (peso 1) > Media (peso 2) > Baja (peso 3).
   *(Respaldo: `app/models.py` línea 106, `app/blueprints/dashboard.py` líneas 53-58, `app/services/groq_service.py` líneas 67-72)*.
3. **Cálculo de Progreso y Checklist de Subtareas:**
   - La tarea expone propiedades dinámicas: `subtasks_total`, `subtasks_completed` y `subtasks_progress_percent`.
   - `subtasks_progress_percent` retorna `int(round((completed / total) * 100))` o `0` si no existen subtareas.
   - Las subtareas se ordenan ascendentemente según `sort_order` para mantener la secuencia lógica de pasos de la usuaria.
   *(Respaldo: `app/models.py` líneas 133-155)*.
4. **Analizador Flexible de Fechas (`parse_due_date`):**
   - Soporta cadenas estándar ISO con o sin segundos (`YYYY-MM-DDTHH:MM:SS`, `YYYY-MM-DDTHH:MM`, `YYYY-MM-DD`), formatos con espacios y formatos latinoamericanos (`DD/MM/YYYY HH:MM`, `DD/MM/YYYY`, `DD-MM-YYYY`).
   - Si la cadena está vacía o es un valor como "null", "none" o "undefined", devuelve limpiamente `None` sin provocar excepción.
   *(Respaldo: `app/blueprints/tasks.py` líneas 27-60)*.
5. **Inyección de Contexto Dinámico a Pepito IA:**
   - Antes de consultar a Groq, el backend recopila la fecha y hora actual en español, la lista oficial de emprendimientos accesibles por el usuario con sus IDs numéricos, el resumen de métricas y hasta 25 tareas activas y recientes.
   - El modelo tiene prohibición explícita de inventar proyectos que no figuren en la lista provista.
   *(Respaldo: `app/services/groq_service.py` líneas 121-260, 308-387)*.
6. **Protocolo Controlado de Ejecución de Tareas (`task_action`):**
   - El asistente no ejecuta comandos SQL ni llamadas directas; emite un bloque JSON delimitado por ` ```task_action ` al final de su mensaje.
   - El backend intercepta el bloque con expresiones regulares, lo remueve del texto visible para que la usuaria no vea código técnico y valida los datos antes de ejecutar la inserción en base de datos.
   - Si el proyecto no se puede resolver unívocamente, la tarea no se crea y se añade una advertencia al mensaje del chat.
   *(Respaldo: `app/services/groq_service.py` líneas 366-386, 438-600)*.
7. **Regla de Duración y Zona Horaria en Google Calendar:**
   - Si una tarea tiene fecha pero la hora es 00:00, se crea como evento de día completo (`start={"date": "YYYY-MM-DD"}`).
   - Si tiene hora definida, se genera un evento con duración fija de 1 hora bajo la zona horaria `America/Santiago`.
   *(Respaldo: `app/services/google_calendar.py` líneas 173-187)*.
8. **Manejo de Ciclo de Vida de Eventos Externos:**
   - Al editar una tarea, si se le quita la fecha límite y tenía un `google_event_id`, el sistema solicita la eliminación del evento en Google Calendar para no dejar eventos obsoletos en el calendario del teléfono.
   - Al eliminar una tarea local, se intenta remover el evento remoto correspondiente.
   *(Respaldo: `app/blueprints/tasks.py` líneas 421-430, 615-622)*.

---

## 13. AUTENTICACIÓN, AUTORIZACIÓN Y SEGURIDAD

### 13.1 Mecanismos de login y sesiones
- Basado en `Flask-Login` (`LoginManager`).
- Las sesiones se almacenan en cookies de cliente firmadas criptográficamente con `Config.SECRET_KEY`.
- Opción de persistencia extendida con `remember=True` en la función `login_user()`.
- Rutas protegidas mediante el decorador `@login_required`, redirigiendo automáticamente a `/auth/login` cuando la sesión expira o no existe.

### 13.2 Almacenamiento seguro de contraseñas
- Hasheo mediante `werkzeug.security.generate_password_hash(password, method="pbkdf2:sha256")`.
- Verificación con `werkzeug.security.check_password_hash(hash, password)`.
- En ningún punto se almacenan contraseñas en texto plano.

### 13.3 Autorización y aislamiento multiusuario
- Todas las consultas de lectura, actualización y eliminación de tareas, subtareas y conversaciones filtran explícitamente por `user_id == current_user.id` (ej. `get_user_task_or_404(task_id, current_user.id)`).
- Ningún usuario puede ver, modificar o borrar tareas ni conversaciones de otro usuario ingresando manualmente identificadores en la URL.
- En proyectos, la función `get_accessible_projects(user_id)` restringe los registros a los creados por el usuario o a proyectos globales del sistema (`user_id IS NULL`).

### 13.4 Sanitización, validaciones y subida de archivos
- **Avatares de usuario y persistencia en Base de Datos:**
  - Validación estricta de extensiones permitidas: `ALLOWED_AVATAR_EXTENSIONS = {"png", "jpg", "jpeg", "webp"}`.
  - Verificación de tamaño de archivo tanto en el cliente (`validateAvatarFileSize()`) como en el backend: `MAX_AVATAR_SIZE_BYTES = 2 * 1024 * 1024` (2 MB).
  - Persistencia resiliente para entornos efímeros (como Render): La imagen se codifica en Base64 bajo el estándar Data URI (`data:image/<tipo>;base64,...`) y se persiste directamente en la columna `avatar_url` (`Text` / `LONGTEXT`), eliminando la pérdida de avatares tras reinicios o suspensión del servidor.
  - Retrocompatibilidad y limpieza: Si existía un archivo de imagen anterior en el disco local (`/static/uploads/avatars/`), se elimina de forma segura tanto al subir una nueva foto como al pulsar *"Quitar avatar y usar iniciales"*.
- **Sanitización de logs frente a credenciales:**
  - La función `_sanitize_error_message()` en `groq_service.py` y `gemini_service.py` oculta cualquier aparición de claves API (patrones `gsk_...` y `AIza...`) antes de escribir en los archivos de registro o consola.
- **Protección contra Open Redirect:**
  - En el inicio de sesión, el parámetro `next` se valida exigiendo que comience con `/` (`next_page.startswith('/')`), evitando redirecciones hacia dominios maliciosos externos.
- **Mitigación de Stacking Context en Modales:**
  - En `app.js`, se implementa un listener sobre `show.bs.modal` que reubica cualquier modal directamente bajo `document.body` al abrirse, evitando que contextos de apilamiento generados por transformaciones CSS o animaciones dejen el modal atrapado detrás del fondo oscuro (*backdrop*).

---

## 14. INTEGRACIONES EXTERNAS

### 14.1 Groq Cloud API (Asistente Pepito IA)
- **Proveedor:** Groq Inc. (`https://api.groq.com/openai/v1/chat/completions`).
- **Propósito:** Generación de lenguaje natural con tiempos de inferencia ultrarrápidos para brindar asistencia a la emprendedora en tiempo real.
- **Modelo predeterminado:** `openai/gpt-oss-20b` (con fallback dinámico a `openai/gpt-oss-120b` y `qwen/qwen3.8-27b`).
- **Autenticación:** Cabecera HTTP `Authorization: Bearer <GROQ_API_KEY>`.
- **Implementación:** `app/services/groq_service.py`.

### 14.2 Google Calendar API v3 (OAuth2 & Sincronización)
- **Proveedor:** Google Cloud Platform / Google APIs.
- **Propósito:** Reflejar las fechas de entrega, compromisos y tareas en el calendario personal de Google de la usuaria.
- **Alcances (Scopes):** `https://www.googleapis.com/auth/calendar.events`.
- **Tipo de acceso:** `offline` con `prompt="consent"`, asegurando la obtención de un `refresh_token` de larga duración que se almacena en la tabla `users` para sincronizar eventos en background sin solicitar consentimiento reiteradamente.
- **Zona horaria por defecto:** `America/Santiago`.
- **Implementación:** `app/services/google_calendar.py` y `app/blueprints/calendar_bp.py`.

### 14.3 Google Gemini Generative Language API (Legado/Alternativo)
- **Proveedor:** Google AI / Google Cloud.
- **Propósito:** Servicio alternativo de inteligencia artificial basado en `gemini-1.5-flash`.
- **Implementación:** `app/services/gemini_service.py`.

---

## 15. CONFIGURACIÓN Y VARIABLES DE ENTORNO

Todas las configuraciones se cargan desde el entorno o desde un archivo `.env` en la raíz del proyecto mediante `python-dotenv`. La siguiente tabla detalla las **18 variables de entorno** soportadas por el sistema:

| Variable | Tipo / Formato | Obligatoria | Valor por Defecto | Propósito / Descripción | Ejemplo Ficticio |
| :--- | :--- | :---: | :--- | :--- | :--- |
| `FLASK_APP` | String | SÍ | `run.py` | Archivo de entrada para comandos CLI de Flask | `run.py` |
| `FLASK_ENV` | String | NO | `development` | Entorno de ejecución (`development` / `production`) | `production` |
| `FLASK_DEBUG` | Boolean (0/1) | NO | `1` en dev, `0` en prod | Activa o desactiva el recargador y depurador interactivo | `0` |
| `PORT` | Integer | NO | `5000` (en `run.py`) / `5001` (recomendado dev) | Puerto TCP del servidor web. En macOS se recomienda 5001 para evitar conflictos con AirPlay. En Render se inyecta dinámicamente ($PORT). | `5001` (dev) / `10000` (Render) |
| `SECRET_KEY` | String | SÍ (en prod) | `dev-secret-key-gestor-pepito` | Llave secreta criptográfica para firmar cookies de sesión y mensajes flash | `c4b18f8e7a63d90...` (token_hex 32) |
| `DATABASE_URL` | URI String | NO | `mysql+pymysql://...` | URI completa de conexión a MySQL / TiDB Cloud. Si existe, tiene prioridad sobre variables individuales. | Dev: `mysql+pymysql://pepito_usr:P@ss123@127.0.0.1:3306/gestor_pepito`<br>Prod: `mysql+pymysql://<USUARIO_TIDB>.<PREFIJO>:<PASSWORD>@gateway01.us-east-1.prod.aws.tidbcloud.com:4000/gestor_pepito` |
| `MYSQL_USER` | String | SÍ* | `USUARIO` | Usuario de la base de datos MySQL (si no se usa DATABASE_URL) | `marcia_db` |
| `MYSQL_PASSWORD` | String | SÍ* | `PASSWORD` | Contraseña del usuario MySQL | `MiClaveSegura2026!` |
| `MYSQL_HOST` | String | SÍ* | `localhost` | Host o dirección IP del servidor MySQL | `127.0.0.1` |
| `MYSQL_PORT` | Integer | NO | `3306` | Puerto de escucha del motor MySQL (3306 estándar / 4000 en TiDB Cloud) | `3306` |
| `MYSQL_DATABASE` | String | SÍ* | `gestor_pepito` | Nombre de la base de datos MySQL creada | `gestor_pepito` |
| `GROQ_API_KEY` | String | SÍ (para IA) | `""` | Clave API de Groq Cloud para Pepito IA | `gsk_<TOKEN_SECRETO>` |
| `GROQ_MODEL` | String | NO | `openai/gpt-oss-20b` | Identificador del modelo de inferencia en Groq Cloud | `openai/gpt-oss-20b` |
| `GOOGLE_CLIENT_ID` | String | SÍ (para GCal) | `""` | ID de cliente OAuth2 web emitido por Google Cloud Console | `123456789-xyz.apps.googleusercontent.com` |
| `GOOGLE_CLIENT_SECRET` | String | SÍ (para GCal) | `""` | Secreto de cliente OAuth2 emitido por Google Cloud Console | `GOCSPX-<TOKEN_SECRETO>` |
| `GOOGLE_REDIRECT_URI` | URI String | NO | `http://127.0.0.1:5001/calendar/oauth/callback` | URI de retorno autorizada en Google Cloud Console para OAuth2. En producción debe apuntar a la URL pública HTTPS de Render. | Dev: `http://127.0.0.1:5001/calendar/oauth/callback`<br>Prod: `https://gestor-pepito.onrender.com/calendar/oauth/callback` |
| `GEMINI_API_KEY` | String | NO | `""` | Clave API de Google Gemini (proveedor IA opcional/legado) | `AIzaSyD-<TOKEN_SECRETO>` |
| `GEMINI_MODEL` | String | NO | `gemini-1.5-flash` | Modelo de Google Gemini | `gemini-1.5-flash` |

*\* Obligatoria si no se define la variable `DATABASE_URL`.*

### 15.1 Variables de entorno configuradas en el entorno productivo Cloud (Render)

En el servicio web en producción alojado en Render (`gestor-pepito`), se encuentran provisionadas las siguientes variables de entorno:

1. **`SECRET_KEY`**: Cadena aleatoria de 64 caracteres hexadecimales generada mediante `python -c "import secrets; print(secrets.token_hex(32))"`, garantizando la protección estricta contra falsificación de cookies de sesión firmadas por Werkzeug/Flask.
2. **`DATABASE_URL`**: Conexión directa hacia el clúster Serverless de TiDB Cloud en AWS `us-east-1` (puerto `4000`), estructurada bajo el esquema obligatorio `mysql+pymysql://<USUARIO_TIDB>.<PREFIJO>:<PASSWORD>@gateway01.us-east-1.prod.aws.tidbcloud.com:4000/gestor_pepito`. La función `build_engine_options()` en `app/config.py` detecta la presencia de `tidbcloud.com` y habilita automáticamente el contexto seguro TLS (`ssl.create_default_context()`).
3. **`GROQ_API_KEY`**: Clave de autorización para el servicio de inferencia ultrarrápida de Groq Cloud (`gsk_...`), posibilitando la atención conversacional y la generación de acciones estructuradas de Pepito IA.
4. **`GROQ_MODEL`**: Fijado explícitamente en `openai/gpt-oss-20b` (con tolerancia automática a fallos hacia `openai/gpt-oss-120b` y `qwen/qwen3.8-27b`).
5. **`GOOGLE_CLIENT_ID`** y **`GOOGLE_CLIENT_SECRET`**: Credenciales de la aplicación web registradas en Google Cloud Platform bajo el proyecto A+S CFT Maule.
6. **`GOOGLE_REDIRECT_URI`**: Fijada exactamente en `https://gestor-pepito.onrender.com/calendar/oauth/callback`, correspondiente a la URI registrada y autorizada en Google Cloud Console para entornos HTTPS.
7. **`PORT`**: Inyectada dinámicamente por la infraestructura de Render (puerto `10000`), a la cual Gunicorn se enlaza en modo escucha mediante la instrucción `--bind 0.0.0.0:$PORT` en el Start Command.

> [!IMPORTANT]
> **Coherencia Crítica de Puertos en Desarrollo (`PORT` vs. `GOOGLE_REDIRECT_URI`):**
> - En `run.py` (línea 12), el puerto se lee con `int(os.environ.get("PORT", 5000))`, teniendo como fallback el puerto **5000**.
> - Sin embargo, en `.env.example`, `.env` y el fallback de `app/config.py` (línea 68), `GOOGLE_REDIRECT_URI` está configurada explícitamente en el puerto **5001** (`http://127.0.0.1:5001/calendar/oauth/callback`).
> - **Causa técnica del desfase:** En sistemas operativos macOS (Monterey, Ventura, Sonoma, Sequoia), el puerto 5000 suele estar reservado por defecto para el receptor de *AirPlay* del sistema (`AirPlay Receiver`), provocando el error `Address already in use`. Por ello, el desarrollo local y las credenciales de Google OAuth fueron orientadas al puerto **5001**.
> - **Regla de sincronía obligatoria:** Para que el flujo de vinculación con Google Calendar funcione en desarrollo local sin arrojar el error `redirect_uri_mismatch` de Google, **el servidor Flask debe correr en el puerto 5001**. Esto se logra definiendo `PORT=5001` en el archivo `.env` o ejecutando `PORT=5001 python run.py` (o `flask run --port=5001`). Si el desarrollador prefiere ejecutar en el puerto 5000, debe actualizar simultáneamente `GOOGLE_REDIRECT_URI=http://127.0.0.1:5000/calendar/oauth/callback` en su archivo `.env` y en la consola de Google Cloud.

---

## 16. INSTALACIÓN, EJECUCIÓN Y DESPLIEGUE

### 16.1 Requisitos previos
- Sistema Operativo: Linux (Ubuntu 20.04+, Debian 11+), macOS (12+) o Windows (con WSL2 recomendado).
- Python 3.9 o superior instalado (`python3 --version`).
- Servidor de base de datos MySQL 8.0+ o MariaDB 10.4+ en ejecución (o base de datos remota TiDB Cloud Serverless con soporte TLS).
- Gestor de paquetes `pip` y soporte de entornos virtuales `venv`.

### 16.2 Instalación paso a paso
1. **Clonar el repositorio:**
   ```bash
   git clone <URL_REPOSITORIO> gestor-pepito-flask
   cd gestor-pepito-flask
   ```
2. **Crear y activar el entorno virtual:**
   ```bash
   python3 -m venv venv
   # En Linux / macOS:
   source venv/bin/activate
   # En Windows PowerShell:
   .\venv\Scripts\Activate.ps1
   ```
3. **Instalar dependencias de producción:**
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```
4. **Configurar base de datos en MySQL:**
   Acceder a MySQL y crear la base de datos limpia con soporte completo para caracteres UTF-8:
   ```sql
   CREATE DATABASE gestor_pepito CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
   CREATE USER 'pepito_usr'@'localhost' IDENTIFIED BY 'TuClaveSegura2026';
   GRANT ALL PRIVILEGES ON gestor_pepito.* TO 'pepito_usr'@'localhost';
   FLUSH PRIVILEGES;
   ```
5. **Configurar el archivo `.env`:**
   Copiar la plantilla de ejemplo y completar los valores reales:
   ```bash
   cp .env.example .env
   # Editar con nano o vim:
   nano .env
   ```
   *Nota:* Asegurarse de fijar `PORT=5001` para que coincida con `GOOGLE_REDIRECT_URI=http://127.0.0.1:5001/calendar/oauth/callback`.
6. **Ejecutar migraciones de base de datos (Alembic):**
   ```bash
   flask db upgrade
   ```
7. **Poblar datos iniciales de Marcia Guzmán y emprendimientos:**
   ```bash
   flask seed
   ```
   *Salida esperada:*
   ```text
   [SEED] Usuaria creada: Marcia Guzmán (marcia@gestorpepito.cl)
   [SEED] Proyecto creado: El Rinconcito de Emiliano (#F59E0B | UtensilsCrossed)
   [SEED] Proyecto creado: Tierra de Bichos (#10B981 | Sprout)
   [SEED] Proyecto creado: Gigantos Juegos (#6366F1 | PartyPopper)
   [SEED] Proceso de seed finalizado correctamente.
   ```

### 16.3 Ejecución en desarrollo
Para garantizar coherencia con la URI de redirección de Google Calendar configurada en el puerto 5001:

```bash
# Opción 1: Ejecución directa con run.py definiendo el puerto 5001 (Recomendado)
PORT=5001 python run.py
```
O utilizando la CLI de Flask:
```bash
# Opción 2: CLI de Flask en puerto 5001
flask run --host=0.0.0.0 --port=5001
```
La aplicación estará accesible en: `http://localhost:5001` (o `http://127.0.0.1:5001`).

### 16.4 Despliegue en producción: Componentes del Repo vs. Recomendaciones

> [!NOTE]
> **Distinción entre Archivos del Repositorio y Recomendaciones de Servidor:**
> - **Incluido en el repositorio:** `wsgi.py` (punto de entrada WSGI), `run.py` (entrypoint de desarrollo), `requirements.txt` (que incluye `gunicorn==22.0.0`), `app/seed.py`, `migrations/` y `.env.example`.
> - **NO incluido en el repositorio (Recomendaciones de administración externa):** Archivos de unidad de Linux Systemd (`/etc/systemd/system/gestorpepito.service`), archivos de sitios de Nginx (`/etc/nginx/sites-available/`) y certificados SSL con Certbot. Estos corresponden a configuraciones del sistema operativo anfitrión que el equipo de operaciones debe aprovisionar según su infraestructura.

#### 16.4.1 Arquitectura de Despliegue en Producción Implementada (Render PaaS + TiDB Cloud Serverless)

La plataforma Gestor Pepito se encuentra formalmente desplegada y en operación productiva bajo una arquitectura en la nube moderna, desacoplada y de alta resiliencia:

```text
[Cliente / Marcia Guzmán] (Navegador Desktop / Móvil)
         │
         ▼ HTTPS (TLS 1.3)
[Render Edge / Reverse Proxy] (SSL Termination, balanceo, port 443)
         │
         ▼ HTTP (0.0.0.0:$PORT en red privada de contenedor)
[Gunicorn WSGI Server] (2 workers síncronos)
         │
         ▼ wsgi:app -> create_app()
[Flask Application] (Blueprints, Jinja2 SSR, Flask-Login)
         │
    ┌────┴──────────────────────────────┐
    │                                   │
    ▼ TLS 1.2+ (puerto 4000)            ▼ HTTPS (APIs REST)
[TiDB Cloud Serverless]       [Groq Cloud & Google Calendar APIs]
(AWS us-east-1, persistencia   (Inferencia LLM & Agenda OAuth2)
LONGTEXT para avatares Base64)
```

1. **Especificaciones del Servicio Web PaaS (Render):**
   - **Nombre del servicio:** `gestor-pepito`
   - **URL pública en producción:** `https://gestor-pepito.onrender.com`
   - **Región de despliegue:** **Virginia (`us-east`)**. Esta decisión de ingeniería fue crítica para co-ubicar geográficamente el cómputo web con el clúster de base de datos en AWS `us-east-1` (N. Virginia), reduciendo la latencia de ida y vuelta de paquetes TCP (RTT) y optimizando el *handshake* TLS 1.2+.
   - **Entorno de ejecución (Runtime):** `Python 3` (Python 3.11 en contenedor base Linux Ubuntu/Debian).
   - **Plan de cómputo:** Free Tier (`512 MB RAM`, CPU compartida).
   - **Build Command:**
     ```bash
     pip install -r requirements.txt
     ```
   - **Start Command:**
     ```bash
     gunicorn --workers 2 --bind 0.0.0.0:$PORT wsgi:app
     ```
     *Fundamento del comando de inicio:* Se utiliza `wsgi:app` para cargar la instancia expuesta en la raíz del proyecto. Se configuran **2 *workers*** para maximizar la concurrencia dentro del techo estricto de memoria de 512 MB de la capa gratuita, y se enlaza dinámicamente al puerto asignado por Render mediante la variable de entorno `$PORT` (habitualmente el puerto 10000).

2. **Gestión y Mitigación de Desafíos del Entorno Efímero en PaaS:**
   El nivel gratuito de Render presenta dos restricciones operativas esenciales que fueron resueltas mediante decisiones explícitas en el código fuente:
   - **Desafío 1: Suspensión por inactividad (*Spin-down*) y *Cold Starts*:**
     - *Comportamiento del PaaS:* Tras 15 minutos continuos sin recibir solicitudes HTTP entrantes, el contenedor entra en modo de reposo (*spin-down*). La llegada de una nueva petición desencadena un arranque en frío (*cold start*) que toma aproximadamente ~50 segundos mientras el orquestador provisiona el contenedor. Durante este intervalo, cualquier socket TCP previamente abierto hacia bases de datos externas es descartado por firewalls intermedios.
     - *Solución implementada:* En `app/config.py` (función `build_engine_options()`), se fijaron directivas específicas de SQLAlchemy:
       * `pool_recycle = 280`: Fuerza el reciclaje y renovación de las conexiones del pool antes de alcanzar los 300 segundos típicos de cierre por inactividad de gateways en la nube.
       * `pool_pre_ping = True`: Emite un *heartbeat* ligero (`SELECT 1`) en cada conexión antes de utilizarla para atender una petición web. Si la conexión remota fue cerrada por el gateway durante el reposo, SQLAlchemy la descarta transparentemente y abre una nueva conexión válida sin emitir un error 500 al usuario.
   - **Desafío 2: Sistema de Archivos Volátil (Pérdida de Avatares en Disco):**
     - *Comportamiento del PaaS:* En cada despliegue, reinicio o salida del modo de reposo, el contenedor se regenera a partir de la imagen limpia de Git, destruyendo de forma irreversible cualquier archivo escrito en el disco local (`app/static/uploads/avatars/`).
     - *Solución implementada:* Persistencia multimedia directa en base de datos en formato **Data URI Base64** (`data:<mime_type>;base64,<payload>`), eliminando toda dependencia del sistema de archivos local. La columna `avatar_url` de la tabla `users` fue migrada a **`LONGTEXT`** en TiDB Cloud mediante la revisión `0002_avatar_data_url.py` y la instrucción `ALTER TABLE users MODIFY COLUMN avatar_url LONGTEXT NULL;`, permitiendo almacenar de forma perpetua imágenes de hasta 2 MB (~2.8 millones de caracteres en Base64).
   - **Desafío 3: Aprovisionamiento Automatizado del Esquema Inicial:**
     - *Solución implementada:* En `app/__init__.py`, `create_app()` ejecuta de manera segura e idempotente `db.create_all()` dentro de un bloque `try/except` durante el arranque de la aplicación. Esto asegura que si se conecta una base de datos remota recién creada en TiDB Cloud, todas las tablas (`users`, `projects`, `tasks`, `subtasks`, `chat_conversations`, `chat_messages`) y sus restricciones se generen instantáneamente sin requerir acceso por consola SSH.

3. **Compatibilidad TLS/SSL Obligatoria con TiDB Cloud Serverless:**
   - TiDB Cloud Serverless rechaza por diseño conexiones de texto plano sin cifrado en su endpoint público (`gateway01.us-east-1.prod.aws.tidbcloud.com`, puerto 4000).
   - En `app/config.py`, `build_engine_options()` detecta automáticamente si `DATABASE_URL` o `MYSQL_HOST` contienen el dominio `tidbcloud.com` o solicitan SSL, e inyecta dinámicamente un contexto seguro TLS (`ssl.create_default_context()`) en `connect_args['ssl']` para PyMySQL.
   - Este contexto utiliza los certificados de autoridades certificadoras (CA) de confianza integrados en el sistema operativo Linux de Render, logrando una negociación criptográfica TLS 1.2+ transparente sin necesidad de empaquetar certificados `.pem` estáticos en el repositorio Git.

4. **Integración de Google Calendar OAuth2 en Entorno Productivo HTTPS:**
   - **URI de redireccionamiento en producción:** `GOOGLE_REDIRECT_URI=https://gestor-pepito.onrender.com/calendar/oauth/callback`.
   - **Alineación con Google Cloud Console:** Dicha URI fue registrada formalmente en la sección de *URIs de redireccionamiento autorizados* de la consola de Google APIs.
   - **Manejo de terminación SSL:** Render gestiona la terminación TLS en sus balanceadores de carga y reenvía el tráfico interno a Gunicorn inyectando la cabecera `X-Forwarded-Proto: https`. Esto permite que la librería `google-auth-oauthlib` valide correctamente que el flujo de intercambio de código por tokens se ejecuta bajo HTTPS estricto.

#### 16.4.2 Despliegue tradicional en VPS Linux (Nginx + Systemd + Gunicorn - Guía Externa Recomendada)
*(Esta subsección describe la configuración sugerida en el sistema operativo del servidor; estos archivos de configuración de Systemd y Nginx residen en el host y no dentro del repositorio git).*

1. **Servidor WSGI Gunicorn:**
   Instalar dependencias del proyecto (`requirements.txt` ya incluye `gunicorn==22.0.0`):
   ```bash
   pip install -r requirements.txt
   ```
2. **Comando de arranque con Gunicorn:**
   ```bash
   gunicorn -w 3 -b 127.0.0.1:5000 wsgi:app
   ```
3. **Archivo de servicio Systemd recomendado (`/etc/systemd/system/gestorpepito.service` en el host):**
   ```ini
   [Unit]
   Description=Instancia Gunicorn para Gestor Pepito
   After=network.target mysql.service

   [Service]
   User=www-data
   Group=www-data
   WorkingDirectory=/var/www/gestor-pepito-flask
   Environment="PATH=/var/www/gestor-pepito-flask/venv/bin"
   ExecStart=/var/www/gestor-pepito-flask/venv/bin/gunicorn --workers 3 --bind 127.0.0.1:5000 wsgi:app
   Restart=always

   [Install]
   WantedBy=multi-user.target
   ```
4. **Proxy inverso Nginx con SSL (Certbot) en el host:**
   Nginx recibe el tráfico HTTPS público (puerto 443) y lo redirige internamente a `127.0.0.1:5000`, gestionando compresión gzip y sirviendo directamente los archivos estáticos de `app/static/`.

---

## 17. DEPENDENCIAS DEL PROYECTO

### 17.1 Dependencias directas
- **`Flask (3.0.3)`**: Motor del servidor web, enrutamiento, contextos de aplicación y renderizado Jinja2.
- **`Flask-SQLAlchemy (3.1.1)`**: Capa de abstracción relacional. Gestiona transacciones, sesiones y consultas hacia MySQL.
- **`Flask-Login (0.6.3)`**: Gestión segura de sesiones de usuario en cookies firmadas.
- **`Flask-Migrate (4.0.7)`**: Wrapper de Alembic para versionado y aplicación de migraciones de base de datos.
- **`Werkzeug (3.0.4)`**: Primitivas WSGI, hasheo de contraseñas (`pbkdf2:sha256`) y `secure_filename`.
- **`gunicorn (22.0.0)`**: Servidor HTTP WSGI para ejecución y despliegue en producción (Render / Linux).
- **`PyMySQL (1.1.1)`**: Conector cliente para el protocolo de red de MySQL en Python puro.
- **`cryptography (43.0.1)`**: Criptografía para soportar autenticación SHA-256 en MySQL 8.
- **`python-dotenv (1.0.1)`**: Inyección automática de variables desde `.env` al entorno de ejecución `os.environ`.
- **`groq (>=0.11.0)`**: Cliente de alto rendimiento para interactuar con los LLMs alojados en Groq Cloud.
- **`google-api-python-client (2.149.0)`**: Cliente oficial de Google APIs para la API de Calendar v3.
- **`google-auth-httplib2 (0.2.0)`** y **`google-auth-oauthlib (1.2.1)`**: Manejo del flujo OAuth2 web.
- **`google-generativeai (0.8.3)`**: Cliente de Google Gemini (módulo de IA alternativo/legado).

### 17.2 Evaluación de dependencias críticas o vulnerabilidades
- Las versiones están fijadas de manera explícita en `requirements.txt` garantizando reproducibilidad exacta de compilación.
- No se utilizan paquetes abandonados; todas las librerías corresponden a versiones estables y mantenidas activamente.

---

## 18. PRUEBAS Y CALIDAD DE SOFTWARE

### 18.1 Estrategia de testing
- **Estado actual en el repositorio:** El proyecto cuenta con validación manual extensiva y scripts de inicialización idempotentes (`app/seed.py`). No existen archivos de pruebas automatizadas unitarias creados en el repositorio en esta versión (`pytest` / `unittest` no incluidos formalmente en la raíz).
- **Estrategia de testing recomendada para próximas iteraciones:**
  1. **Pruebas Unitarias (`tests/test_models.py`):**
     - Verificación del método `User.check_password()` y `User.set_password()`.
     - Verificación de cálculos de subtareas (`subtasks_progress_percent`).
     - Verificación del generador de slugs (`generate_slug`).
     - Verificación del analizador de fechas (`parse_due_date`).
  2. **Pruebas de Integración (`tests/test_blueprints.py`):**
     - Prueba de login con credenciales válidas e inválidas.
     - Prueba de la regla de borrado seguro de proyectos (crear proyecto con tarea e intentar borrarlo esperando código de estado 302 y flash de error).
     - Prueba del endpoint de toggle de subtareas (`/tasks/subtasks/<id>/toggle`) verificando respuesta JSON `200 OK`.
  3. **Mocks de Servicios Externos (`tests/test_services.py`):**
     - Mock de `groq.Groq.chat.completions.create` para simular respuestas de Pepito IA sin consumir cuota de API.
     - Mock de `GoogleCalendarService` para verificar la generación correcta de payloads de eventos.

### 18.2 Linters y formateadores
- El código sigue las pautas oficiales de estilo **PEP 8**.
- Se recomienda el uso de `flake8`, `black` y `isort`:
  ```bash
  pip install flake8 black
  flake8 app/ run.py --max-line-length=100
  black --check app/ run.py
  ```

---

## 19. MANEJO DE ERRORES, LOGS Y OBSERVABILIDAD

### 19.1 Errores controlados y degradación elegante
- **Falta de API Keys externas:**
  - Si falta `GROQ_API_KEY`, el chat no colapsa ni lanza error 500: muestra una alerta amarilla amigable en la interfaz indicando cómo configurarla y guarda el mensaje del usuario en la base de datos.
  - Si falta la configuración de Google Calendar (`GOOGLE_CLIENT_ID` o `GOOGLE_CLIENT_SECRET`), el botón de conectar se desactiva y el sistema informa que se requiere configuración en `.env`.
- **Fallas de conectividad o cuota de Groq:**
  - `groq_service.py` intercepta códigos HTTP 401/403 (clave inválida), 429 (límite de cuota) o errores de red, retornando mensajes en español redactados en tono empático y profesional sin exponer detalles técnicos ni trazas de error al usuario final.
- **Falla en Google Calendar durante creación de tarea:**
  - Si al crear una tarea falla la sincronización con Google, la tarea se guarda correctamente en MySQL y se marca con `sync_pending = True` para reintento posterior, garantizando que nunca se pierda la información local.

### 19.2 Estrategia de logging
- Utilización del módulo estándar de Python `logging` (`logger = logging.getLogger(__name__)`).
- Registro de advertencias (`logger.warning`) y errores (`logger.error`) en servicios de IA y calendario.
- Sanitización estricta mediante `_sanitize_error_message()` para evitar fuga de credenciales en logs del servidor.

---

## 20. RENDIMIENTO, OPTIMIZACIÓN Y ESCALABILIDAD

1. **Lazy Loading en Relaciones SQLAlchemy:**
   - Las relaciones `projects`, `tasks`, `subtasks`, `conversations` y `messages` están configuradas con `lazy="dynamic"`. Esto permite aplicar filtros (`.filter_by()`, `.count()`, `.order_by()`) directamente a nivel de base de datos antes de cargar colecciones completas en memoria RAM.
2. **Límite de Tokens y Paginación en Contexto de IA:**
   - Para no exceder los límites de tokens por minuto (TPM) ni encarecer las consultas en Groq, la función `build_user_context()` acota las tareas enviadas a un máximo de 25 (`DEFAULT_MAX_CONTEXT_TASKS = 25`) y el historial a los últimos 10 mensajes (`DEFAULT_MAX_HISTORY_MESSAGES = 10`), priorizando tareas activas de urgencia y fecha próxima.
3. **Optimización de Cargas AJAX:**
   - La interacción con el checklist de subtareas envía payloads JSON microscópicos (< 200 bytes) y actualiza solo las partes requeridas del DOM, reduciendo drásticamente el consumo de ancho de banda en conexiones móviles lentas.
4. **Persistencia Directa de Avatares en Base de Datos:**
   - Para evitar la pérdida de fotografías en servidores con sistema de archivos efímero (como Render), los avatares se almacenan como Data URIs Base64 (`data:image/<tipo>;base64,...`) en la columna `avatar_url` (`LONGTEXT` en MySQL), sirviéndose directamente en línea sin depender de almacenamiento local volátil.
5. **Índices en Base de Datos:**
   - Índices únicos sobre `users.email` y `projects.slug`, optimizando las consultas de búsqueda y validación de unicidad.

---

## 21. ESTADO ACTUAL DEL PROYECTO Y DEUDA TÉCNICA

### 21.1 Estado de implementación de las fases del proyecto (Fases 1 a 6 de Agent.md + Fase 7 de Despliegue Cloud)

| Fase en `Agent.md` | Descripción | Estado en Código | Detalle |
| :---: | :--- | :---: | :--- |
| **Fase 1** | Estructura base, configuración, modelos y layout responsive | **100% Completada** | `create_app()`, extensiones, 6 modelos ORM, `base.html` y `style.css`. |
| **Fase 2** | Conexión MySQL, migraciones, seed idempotente y autenticación | **100% Completada** | Migración `0001_inicial.py`, `flask seed`, login/register/logout. |
| **Fase 3** | CRUD Proyectos (con borrado seguro), CRUD Tareas y Dashboard real | **100% Completada** | Regla anti-cascade implementada, filtros, prioridades, métricas en vivo. |
| **Fase 4** | Ajustes (5 temas, perfil, avatar local) y gestión de subtareas | **100% Completada** | `settings.py`, checklist dinámico AJAX, subida de avatar local 2 MB. |
| **Fase 5** | Integración Asistente IA (chat, contexto y creación de tareas) | **100% Completada** | Implementado con **Groq API** (`groq_service.py`) y conservado Gemini como opción secundaria. |
| **Fase 6** | Integración y sincronización con Google Calendar API | **100% Completada** | OAuth2 offline, vista de calendario mensual, sincronización manual y automática. |
| **Fase 7** | Despliegue en Producción Cloud y Persistencia Resiliente | **100% Completada** | Despliegue operativo en PaaS Render (`https://gestor-pepito.onrender.com`, Virginia `us-east`), clúster Serverless de TiDB Cloud (AWS `us-east-1`, TLS 1.2+ obligatorio, puerto 4000), servidor WSGI Gunicorn (2 workers), migración `0002_avatar_data_url.py` (`LONGTEXT`) para persistencia ante filesystem efímero y Google OAuth2 productivo. |

### 21.2 Deuda técnica y oportunidades de mejora identificadas
1. **Código Legado / Coexistencia de Servicios IA:**
   - Existen dos servicios de IA: `groq_service.py` (activo en el blueprint `chat.py`) y `gemini_service.py` (legado/inactivo). Aunque ambos son funcionales, convendría refactorizarlos bajo una interfaz abstracta común (`BaseAIService`) si se desea alternar formalmente entre proveedores mediante configuración en `.env`.
2. **Suite de Pruebas Automatizadas:**
   - El proyecto carece de una suite de tests con `pytest` que valide automáticamente los endpoints y modelos en pipelines de CI/CD.
3. **Paginación en Listado de Tareas:**
   - El listado de tareas actualmente ejecuta `.all()` sobre la consulta filtrada. Si la usuaria llega a registrar cientos de tareas, se recomienda implementar paginación mediante `flask_sqlalchemy.pagination`.
4. **Sincronización Bidireccional Asíncrona con Google Calendar:**
   - La sincronización actual se ejecuta de forma síncrona dentro del ciclo de vida de la petición HTTP. Si la red es lenta, la usuaria puede percibir demoras de 1 a 2 segundos. En el futuro podría utilizarse una cola ligera de tareas en segundo plano (como Celery o RQ con Redis).

---

## 22. MATERIAL PARA PRESENTACIONES (PITCH, DEFENSA Y DEMO)

### 22.1 Propuesta de valor
*"Gestor Pepito transforma el caos operativo del multinegocio en claridad diaria. Centraliza tres emprendimientos en un único panel visual e intuitivo, con un asistente de inteligencia artificial que no solo responde dudas, sino que crea tareas en la base de datos y las sincroniza con el calendario móvil de la emprendedora."*

### 22.2 Diferenciadores clave frente a herramientas convencionales (Trello, Notion, Asana)
- **Diseñado a la medida comunitaria:** No requiere configurar tableros abstractos ni lidiar con interfaces en inglés pensadas para corporaciones; está adaptado al lenguaje y realidad de Marcia Guzmán.
- **Identidad cromática por negocio:** Cada proyecto tiene su propio color e ícono que tiñe bordes, etiquetas y celdas de calendario, facilitando la distinción visual instantánea.
- **Asistente IA con ejecución real:** A diferencia de chatbots aislados que solo dan consejos, Pepito IA consulta las tareas reales en la base de datos y crea tareas directamente cuando la usuaria se lo pide.
- **Ligereza técnica extrema:** Sin dependencias pesadas de Node.js o frameworks SPA que aumenten el peso de descarga; carga rápida en teléfonos de gama baja en zonas rurales o con baja conectividad en la Región del Maule.

### 22.3 Métricas y cifras del código para presentar
- **Módulos / Blueprints:** 7 módulos funcionales (`auth`, `dashboard`, `projects`, `tasks`, `chat`, `calendar`, `settings`).
- **Servicios de integración:** 3 servicios desacoplados (`Groq`, `Google Calendar`, `Gemini`).
- **Tablas de base de datos:** 6 entidades relacionales fuertemente tipadas y normalizadas.
- **Plantillas HTML:** 12 vistas responsivas completas con soporte móvil nativo (Offcanvas).
- **Temas visuales:** 5 paletas cromáticas completas diseñadas para accesibilidad y alto contraste.
- **Catálogo de íconos:** 24 íconos semánticos de Bootstrap Icons para clasificar negocios.

### 22.4 Guión sugerido para Demo en vivo (Paso a paso para defensa)
1. **Paso 1: Inicio y Dashboard (1 minuto):** Iniciar sesión con la cuenta de Marcia. Mostrar cómo el Dashboard resume en tiempo real las métricas operativas de los tres negocios (*El Rinconcito de Emiliano*, *Tierra de Bichos* y *Gigantos Juegos*).
2. **Paso 2: Creación de Tarea con Subtareas Dinámicas (1.5 minutos):** Ir a *Tareas* -> *Nueva Tarea*. Crear una tarea en *El Rinconcito de Emiliano* con fecha límite y tres subtareas. Mostrar cómo se pueden reordenar con las flechas. Guardar y marcar una subtarea en la tarjeta, mostrando la barra de progreso reactiva vía AJAX.
3. **Paso 3: Interacción en vivo con Pepito IA (2 minutos):** Entrar al *Asistente*. Preguntarle: *"¿Qué tengo urgente hoy?"*. Mostrar cómo la respuesta se basa en las tareas reales. Luego instruir: *"Anota una tarea urgente en Tierra de Bichos para entregar plantas suculentas mañana a las 16:00"*. Mostrar la respuesta de Pepito IA confirmando la creación y luego verificar que la tarea ya figura en el listado general.
4. **Paso 4: Calendario y Sincronización Google (1.5 minutos):** Ir a *Calendario*. Mostrar la cuadrícula mensual con las tareas agrupadas por día. Filtrar por la píldora de *Tierra de Bichos*. Mostrar la integración con Google Calendar.
5. **Paso 5: Personalización y Accesibilidad (1 minuto):** Ir a *Ajustes*. Cambiar el tema a *Bosque* o *Atardecer*. Mostrar cómo la barra lateral y los contrastes cambian al instante.

### 22.5 Mensajes clave para audiencias técnica y no técnica
- **Audiencia No Técnica (Directivos, Socios Comunitarios, Evaluadores de Impacto):**
  - "Esta plataforma le ahorra horas de desorganización a una microempresaria real de nuestra región, asegurando que ningún pedido o evento familiar se quede sin atender."
  - "El asistente habla en lenguaje sencillo y amigable, permitiéndole a Marcia dictar o escribir sus tareas sin tener que rellenar formularios engorrosos."
- **Audiencia Técnica (Comisión Evaluadora, Desarrolladores Senior):**
  - "Implementación limpia del patrón Application Factory en Flask 3 con Blueprints modulares."
  - "Seguridad reforzada: hasheo PBKDF2-SHA256, regla de borrado seguro contra cascada, aislamiento de datos por usuario y sanitización estricta de tokens en logs."
  - "Integración avanzada de LLM con Function Calling / Structured Outputs vía bloques controlados de acción (`task_action`), combinando la velocidad de Groq con la persistencia en MySQL."

---

## 23. MATERIAL PARA EL MANUAL DE USUARIO

### 23.1 Prerrequisitos del usuario final
- Dispositivo: Computador de escritorio, notebook, tablet o teléfono inteligente.
- Navegador recomendado: Google Chrome, Mozilla Firefox, Microsoft Edge o Safari actualizados.
- Conexión a internet estable.
- Cuenta de Google (opcional, solo requerida si desea sincronizar con Google Calendar).

### 23.2 Primeros pasos (Guía de inicio rápido)
1. Ingrese a la dirección web provista por el equipo técnico (ej. `http://localhost:5001/` en desarrollo local con puerto sincronizado).
2. Escriba su correo y contraseña. Si es su primera vez, utilice las credenciales iniciales provistas por el administrador (`marcia@gestorpepito.cl` / `[contraseña inicial definida en seed]`).
3. Al ingresar, observará el menú en la barra lateral izquierda. En teléfonos móviles, toque el botón con tres líneas en la parte superior derecha para abrir el menú.
4. Le recomendamos ir primero a **Ajustes** para cambiar su contraseña inicial por una personal y elegir el tema de color que más le agrade.

### 23.3 Preguntas frecuentes (FAQ deducibles del código)

**¿Por qué no puedo eliminar un emprendimiento si ya no lo uso?**
> Por seguridad, el sistema no permite borrar un negocio que tenga tareas registradas (pendientes o terminadas), para evitar que pierda su historial de entregas. Si realmente desea eliminarlo, primero debe eliminar las tareas asociadas a ese negocio.

**¿Qué pasa si no tengo conexión a Google Calendar?**
> Puede seguir usando Gestor Pepito normalmente. Todas sus tareas, fechas y recordatorios se guardan en el sistema y se muestran en el calendario web interno. La vinculación con Google Calendar es una ventaja opcional para ver sus tareas en la app de su celular.

**¿Pepito IA puede inventar tareas o confundir mis negocios?**
> No. El asistente está programado con reglas estrictas que le exigen conocer únicamente sus emprendimientos registrados. Si le pide crear una tarea pero no indica para cuál de sus tres negocios es, Pepito IA le preguntará amablemente para cuál desea registrarla antes de guardarla.

**¿Qué formatos de imagen puedo subir para mi foto de perfil?**
> Puede subir archivos en formato PNG, JPG, JPEG o WEBP con un tamaño máximo de 2 Megabytes (MB). Si su imagen es muy pesada, el sistema le avisará antes de subirla.

### 23.4 Solución de problemas y tabla de mensajes de error comunes

| Mensaje de Error en Pantalla | Causa | Solución Paso a Paso |
| :--- | :--- | :--- |
| *"Por favor, ingresa tu correo electrónico y contraseña."* | Intentó presionar Ingresar dejando campos vacíos. | Complete ambos campos en el formulario de inicio de sesión. |
| *"Correo electrónico o contraseña incorrectos."* | La contraseña o el correo no coinciden con los registros. | Verifique que las mayúsculas no estén activadas y reintente. Si olvidó la clave, contacte al administrador. |
| *"No se puede eliminar '...' porque tiene X tarea(s) asociada(s)."* | Regla de borrado seguro activa. | Vaya a la sección Tareas, filtre por ese negocio y elimine o reasigne sus tareas antes de borrar el proyecto. |
| *"Ya existe un proyecto con el identificador (slug) '...'."* | Intentó crear o editar un proyecto con un nombre o slug repetido. | Cambie ligeramente el nombre del negocio para generar un identificador único. |
| *"El formato de la fecha de vencimiento no es válido."* | La fecha ingresada no corresponde a un formato reconocido. | Utilice el selector de fecha y hora del sistema para elegir día y hora. |
| *"⚠️ Configura la variable GROQ_API_KEY en tu archivo .env..."* | El servidor no tiene configurada la clave de Groq. | Contacte al equipo técnico para que configure la variable en el archivo de configuración del servidor. |
| *"⚠️ La imagen supera el tamaño máximo permitido de 2 MB."* | La fotografía seleccionada para el avatar es demasiado pesada. | Reduzca la resolución de la foto o elija una imagen más liviana de hasta 2 MB. |
| *"La contraseña actual ingresada es incorrecta."* | Al intentar cambiar de clave en Ajustes, escribió mal su clave vigente. | Escriba su contraseña actual correctamente antes de definir la nueva. |

### 23.5 Lista de capturas de pantalla sugeridas para el manual de usuario

Para la confección visual del Manual de Usuario final, se recomienda capturar las siguientes 12 pantallas en alta resolución (1920x1080 para escritorio y 390x844 para vistas móviles):

| ID Sugerido | Vista / Pantalla | Propósito en el Manual de Usuario | Elementos Clave que Deben Mostrarse |
| :--- | :--- | :--- | :--- |
| **CAP-01** | Inicio de Sesión (`/auth/login`) | Ilustrar el acceso inicial seguro al sistema | Formulario limpio, campos de correo y contraseña, casilla "Mantener mi sesión iniciada" y botón de acceso. |
| **CAP-02** | Dashboard General Desktop (`/`) | Mostrar la visión panorámica de la jornada | 4 tarjetas de métricas numéricas, tarjetas de los 3 emprendimientos con su borde coloreado e ícono, y lista de próximas tareas prioritarias. |
| **CAP-03** | Menú Offcanvas en Móvil (`/`) | Explicar la navegación en teléfonos inteligentes | Barra superior móvil (`.mobile-topbar`), botón hamburguesa desplegando el menú lateral sobre el contenido, perfil y botones de sección. |
| **CAP-04** | Mis Emprendimientos (`/projects/`) | Enseñar la gestión de múltiples negocios | Tarjetas de *El Rinconcito de Emiliano*, *Tierra de Bichos* y *Gigantos Juegos*, estadísticas de tareas activas y candado de borrado seguro. |
| **CAP-05** | Formulario de Emprendimiento (`/projects/create`) | Guiar en la creación de un nuevo proyecto | Selector dual de color (HTML5 color picker + input hexadecimal), vista previa en vivo del badge e ícono, y grilla de 24 íconos semánticos. |
| **CAP-06** | Listado de Tareas con Filtros (`/tasks/`) | Explicar la búsqueda y organización de compromisos | Desplegables de filtro por emprendimiento y estado, tareas con bordes de color, badges de prioridad (*Urgente, Alta, Media, Baja*) y fechas límites. |
| **CAP-07** | Formulario de Tarea y Subtareas (`/tasks/create`) | Demostrar cómo estructurar una tarea compleja | Campos de título, proyecto, prioridad, selector de fecha/hora y la sección dinámica de subtareas con botones de agregar, subir, bajar y eliminar. |
| **CAP-08** | Checklist Interactivo en Tarjeta (`/tasks/`) | Ilustrar el avance paso a paso sin recargar | Tarea con checklist desplegado, paso marcado con checkbox, texto tachado en tiempo real y barra de progreso calculada (ej. 67%). |
| **CAP-09** | Asistente Pepito IA: Estado Vacío (`/chat/`) | Mostrar cómo iniciar una interacción con IA | Avatar del robot, mensaje de bienvenida personalizado y chips de sugerencias interactivas (*"¿Qué tengo urgente hoy?"*, etc.). |
| **CAP-10** | Conversación y Acción de Tarea en Chat (`/chat/`) | Explicar la creación de tareas en lenguaje natural | Diálogo con burbujas de usuario y asistente, confirmación de creación de tarea con badge verde y fecha calculada automáticamente. |
| **CAP-11** | Calendario Mensual con Filtros (`/calendar/`) | Guiar en la visualización temporal de compromisos | Cabecera del mes, barra de píldoras de filtro por negocio, matriz semanal (lunes a domingo), badges de tareas en celdas y estado de Google Calendar. |
| **CAP-12** | Ajustes y Personalización (`/settings/`) | Demostrar personalización visual y seguridad | Grilla de los 5 temas visuales con sus muestras cromáticas, vista previa del avatar circular, formulario de subida (máx. 2 MB) y cambio de contraseña. |

### 23.6 Catálogo exhaustivo de mensajes flash y notificaciones del sistema (Textos literales)

A continuación se documentan todos los textos literales que la aplicación emite a través del sistema de mensajería flash de Flask (`get_flashed_messages`) o en las respuestas visuales de Pepito IA, junto con su categoría visual y su significado para el usuario y el soporte técnico:

#### A. Mensajes del Módulo de Autenticación (`app/blueprints/auth.py`)
- `[warning]` `"Por favor, ingresa tu correo electrónico y contraseña."` -> Emitido al enviar el formulario de login con uno o ambos campos vacíos.
- `[success]` `"¡Bienvenida de vuelta, {user.full_name}!"` -> Emitido al autenticar satisfactoriamente la sesión.
- `[danger]` `"Correo electrónico o contraseña incorrectos."` -> Emitido cuando el correo no existe o la contraseña no coincide con el hash almacenado.
- `[warning]` `"Todos los campos son obligatorios para registrarse."` -> Emitido en registro si falta nombre, correo o contraseña.
- `[warning]` `"La contraseña debe tener al menos 6 caracteres."` -> Emitido en registro si la clave tiene menos de 6 caracteres.
- `[danger]` `"Ya existe una cuenta registrada con ese correo electrónico."` -> Emitido si el email ya está en uso en `users`.
- `[success]` `"Cuenta creada exitosamente. ¡Hola, {new_user.full_name}!"` -> Emitido tras registrar un nuevo usuario con éxito.
- `[info]` `"Has cerrado sesión correctamente."` -> Emitido tras cerrar la sesión con `logout_user()`.
- `[warning]` `"Por favor, inicia sesión para acceder a esta sección."` -> Mensaje predeterminado de `Flask-Login` al intentar acceder a rutas protegidas sin sesión.

#### B. Mensajes del Módulo de Emprendimientos (`app/blueprints/projects.py`)
- `[warning]` `"El nombre del proyecto es obligatorio."` -> Emitido al crear o editar si el nombre viene vacío.
- `[warning]` `"El color debe estar en formato hexadecimal válido (ej. #F59E0B)."` -> Emitido al crear o editar si el color no cumple la expresión regular `^#[0-9A-Fa-f]{6}$`.
- `[danger]` `"Ya existe un proyecto con el identificador (slug) '{slug}'. Elige otro nombre o slug."` -> Emitido en creación si el slug autogenerado colisiona con un proyecto existente.
- `[danger]` `"El slug '{slug}' ya está en uso por otro emprendimiento."` -> Emitido en edición si el nuevo slug colisiona con otro proyecto diferente al actual.
- `[success]` `"Emprendimiento '{new_project.name}' creado exitosamente."` -> Emitido tras persistir un nuevo proyecto.
- `[success]` `"Emprendimiento '{project.name}' actualizado correctamente."` -> Emitido tras guardar cambios en un proyecto.
- `[danger]` `"No se puede eliminar '{project.name}' porque tiene {task_count} tarea(s) asociada(s). Elimina o reasigna sus tareas primero para evitar pérdida accidental de información."` -> **Regla de borrado seguro:** Bloquea la eliminación si existen tareas vinculadas.
- `[info]` `"Emprendimiento '{project_name}' eliminado correctamente."` -> Emitido tras eliminar un proyecto sin tareas.

#### C. Mensajes del Módulo de Tareas (`app/blueprints/tasks.py`)
- `[warning]` `"Primero debes crear al menos un emprendimiento para registrar tareas."` -> Emitido al intentar crear una tarea si no existe ningún proyecto registrado.
- `[warning]` `"El título de la tarea es obligatorio."` -> Emitido al crear o editar si el campo `title` está vacío.
- `[warning]` `"Selecciona un emprendimiento válido para la tarea."` (o `"Selecciona un emprendimiento válido."`) -> Emitido si el `project_id` no existe o no es accesible por el usuario.
- `[warning]` `"El formato de la fecha de vencimiento no es válido."` -> Emitido si la cadena de fecha no pudo ser interpretada por `parse_due_date`.
- `[success]` `"Tarea '{new_task.title}' creada correctamente."` -> Emitido tras guardar una nueva tarea en la base de datos.
- `[success]` `"Tarea '{task.title}' actualizada correctamente."` -> Emitido tras guardar modificaciones en una tarea.
- `[warning]` `"Escribe un título para agregar la subtarea."` -> Emitido si se intenta añadir un paso al checklist con título vacío.
- `[success]` `"Estado de '{task.title}' actualizado a '{task.status}'."` -> Emitido al alternar rápidamente el estado de una tarea entre pendiente/completada.
- `[info]` `"Tarea '{task_title}' eliminada."` -> Emitido tras borrar una tarea de la base de datos.

#### D. Mensajes del Módulo de Asistente IA (`app/blueprints/chat.py`)
- `[warning]` `"Escribe un mensaje para consultar a Pepito IA."` -> Emitido al enviar un mensaje vacío en el chat.
- `[warning]` `"Configura la variable GROQ_API_KEY en tu archivo .env para activar las respuestas de Pepito IA."` -> Emitido si la clave de Groq es un placeholder o está vacía.
- `[warning]` `"Pepito IA no pudo conectarse con Groq en este intento. Se registró el aviso en la conversación."` -> Emitido ante fallo general de conectividad o cuota con Groq.
- `[success]` `"Tarea '{title}' creada en {project_name} (vence: {due_date}) [Sincronizada con Google Calendar]."` -> Emitido tras la creación automática de una tarea solicitada en lenguaje natural a través de Pepito IA.
- `[warning]` `"El título de la conversación no puede estar vacío."` -> Emitido al intentar renombrar un hilo de chat con un texto en blanco.
- `[success]` `"Conversación renombrada correctamente."` -> Emitido tras actualizar el título de una conversación.
- `[info]` `"Conversación '{deleted_title}' eliminada."` -> Emitido tras borrar un hilo de conversación y sus mensajes.

#### E. Mensajes del Módulo de Calendario y Google Calendar (`app/blueprints/calendar_bp.py`)
- `[warning]` `"Google Calendar no está configurado. Por favor define GOOGLE_CLIENT_ID y GOOGLE_CLIENT_SECRET en las variables de entorno (.env)."` -> Emitido al intentar conectar sin credenciales en el entorno.
- `[danger]` `"No se pudo iniciar la conexión con Google Calendar: {str(exc)}"` -> Emitido si falla la generación de la URL de autorización OAuth2.
- `[info]` `"Autorización con Google cancelada o denegada ({error})."` -> Emitido si la usuaria cancela el consentimiento en la pantalla de Google.
- `[warning]` `"No se recibió código de autorización desde Google."` -> Emitido si la respuesta del callback de Google viene sin parámetro `code`.
- `[success]` `"¡Cuenta de Google Calendar vinculada con éxito! Tus tareas con fecha pueden sincronizarse."` -> Emitido tras canjear satisfactoriamente el código por el `refresh_token`.
- `[danger]` `"No fue posible obtener el token de actualización de Google. Asegúrate de otorgar los permisos en la pantalla de consentimiento e inténtalo de nuevo."` -> Emitido si Google no retorna un `refresh_token` (por no usar `access_type=offline` o consentimiento previo).
- `[info]` `"Tu cuenta de Google Calendar se ha desvinculado correctamente."` -> Emitido tras limpiar el `google_refresh_token` de la base de datos.
- `[info]` `"No existía una cuenta de Google Calendar vinculada."` -> Emitido si se solicita desvincular sin haber estado conectado.
- `[warning]` `"Debes vincular tu cuenta de Google Calendar antes de sincronizar tareas."` -> Emitido al pulsar sincronizar sin cuenta conectada.
- `[info]` `"No tienes tareas con fecha de vencimiento para sincronizar."` -> Emitido si no existen tareas locales con `due_date`.
- `[success]` `"¡Sincronización exitosa! Se sincronizaron {synced_count} tareas en Google Calendar."` -> Emitido al sincronizar todas las tareas programadas sin errores.
- `[warning]` `"Sincronización parcial: {synced_count} tareas sincronizadas y {error_count} con error."` -> Emitido si algunas tareas no pudieron sincronizarse en Google.
- `[danger]` `"No se pudieron sincronizar las tareas con Google Calendar. Verifica la validez de tu conexión."` -> Emitido si todas las tareas fallaron al sincronizar.

#### F. Mensajes del Módulo de Ajustes (`app/blueprints/settings.py`)
- `[warning]` `"El nombre completo no puede estar vacío."` -> Emitido si se envía el perfil sin nombre.
- `[warning]` `"El nombre completo no puede superar los 120 caracteres."` -> Emitido si el nombre es demasiado extenso.
- `[warning]` `"Por favor, ingresa un correo electrónico válido."` -> Emitido si el email no cumple la expresión regular de validación.
- `[danger]` `"Ese correo electrónico ya está siendo utilizado por otra cuenta."` -> Emitido si otro usuario ya posee ese correo.
- `[success]` `"Datos de tu perfil actualizados correctamente."` -> Emitido tras guardar nombre y correo.
- `[warning]` `"Completa la contraseña actual, la nueva contraseña y su confirmación."` -> Emitido al dejar campos vacíos en cambio de clave.
- `[danger]` `"La contraseña actual ingresada es incorrecta."` -> Emitido si la clave actual no pasa `check_password()`.
- `[warning]` `"La nueva contraseña debe tener al menos 6 caracteres."` -> Emitido si la nueva clave es demasiado corta.
- `[danger]` `"La nueva contraseña y su confirmación no coinciden."` -> Emitido si `new_password != confirm_password`.
- `[success]` `"Tu contraseña ha sido actualizada exitosamente."` -> Emitido tras actualizar el hash de la clave.
- `[danger]` `"El tema seleccionado no es válido."` -> Emitido si el tema no figura en `THEME_CATALOG`.
- `[success]` `"Tema visual cambiado a '{theme_label}'."` -> Emitido tras actualizar el tema en la base de datos.
- `[info]` `"Avatar eliminado. Ahora se mostrarán tus iniciales."` -> Emitido tras borrar la foto y volver a iniciales.
- `[danger]` `"Formato de imagen no válido. Solo se permiten archivos PNG, JPG, JPEG o WEBP."` -> Emitido si la extensión del archivo subido no está en el conjunto permitido.
- `[warning]` `"El archivo seleccionado está vacío."` -> Emitido si el archivo subido tiene 0 bytes.
- `[danger]` `"La imagen supera el tamaño máximo permitido de 2 MB."` -> Emitido si el archivo excede los 2,097,152 bytes.
- `[danger]` `"No fue posible guardar el archivo en el servidor. Inténtalo nuevamente."` -> Emitido si ocurre un error de E/S en disco al guardar la imagen.
- `[success]` `"Tu foto de perfil se ha subido y actualizado correctamente."` -> Emitido tras guardar la imagen en disco y vincularla al usuario.
- `[warning]` `"Selecciona un archivo de imagen (PNG, JPG, JPEG o WEBP) para actualizar tu avatar."` -> Emitido si se pulsa subir avatar sin elegir archivo.

#### G. Mensajes textuales del Asistente en la burbuja de chat (`app/services/groq_service.py`)
- `"⚠️ El asistente Pepito IA aún no tiene configurada su clave de acceso. Agrega tu GROQ_API_KEY en el archivo .env y reinicia el servidor para habilitar las respuestas."` -> Emitido cuando la clave de Groq no está definida.
- `"⚠️ La clave GROQ_API_KEY configurada no es válida o no tiene permisos activos. Verifica tu clave en el archivo .env."` -> Emitido ante error HTTP 401 o 403 de la API de Groq.
- `"⚠️ Se alcanzó el límite temporal de consultas en Groq. Por favor, espera unos segundos y vuelve a intentarlo."` -> Emitido ante error HTTP 429 (Rate Limit / Quota Exceeded).
- `"⚠️ En este momento no pude conectarme con el servicio de Pepito IA (Groq). Verifica tu conexión a internet o intenta nuevamente en unos instantes."` -> Emitido ante error de red o timeout del socket.
- `"⚠️ No se pudo crear la tarea porque el título estaba vacío."` -> Emitido si el bloque `task_action` extraído carece de título.
- `"⚠️ No se pudo crear la tarea «{title}» porque no se identificó un emprendimiento válido."` -> Emitido si el proyecto indicado por la IA no coincide con ningún negocio accesible del usuario.
- `"⚠️ Ocurrió un error al guardar la tarea «{title}» en la base de datos."` -> Emitido si falla la transacción SQLAlchemy al insertar la tarea.

---

## 24. GLOSARIO DEL PROYECTO

- **A+S (Aprendizaje más Servicio):** Metodología pedagógica que vincula el aprendizaje de estudiantes técnicos con proyectos de apoyo directo a organizaciones y emprendedores comunitarios de la región.
- **Alembic:** Herramienta de base de datos que permite versionar y aplicar cambios en el esquema de tablas SQL sin perder datos existentes.
- **Application Factory:** Patrón de diseño de software en Flask en el cual la aplicación se construye mediante una función constructora (`create_app()`), permitiendo instanciaciones desacopladas para pruebas y producción.
- **Blueprint:** Componente modular de Flask que agrupa rutas, controladores y vistas de un dominio específico (ej. `auth_bp`, `tasks_bp`).
- **Bootstrap Icons:** Biblioteca de íconos vectoriales webfont desarrollada por el equipo de Bootstrap, referenciada mediante clases `bi bi-*`.
- **Due Date:** Fecha y hora límite en la cual una tarea o entrega debe estar finalizada.
- **Groq Cloud:** Plataforma de infraestructura cloud especializada en unidades de procesamiento de lenguaje LPU (Language Processing Unit), que permite ejecutar modelos de lenguaje con velocidad casi instantánea.
- **Idempotencia:** Propiedad de una operación que produce exactamente el mismo resultado sin importar cuántas veces se ejecute (ejemplo: el comando `flask seed`).
- **OAuth2:** Protocolo estándar de la industria para autorización segura que permite a Gestor Pepito conectarse con Google Calendar sin conocer la contraseña del usuario.
- **Offcanvas:** Componente responsivo de Bootstrap que oculta la barra lateral en pantallas móviles y la despliega suavemente al presionar el menú hamburguesa.
- **PBKDF2-SHA256:** Algoritmo criptográfico de derivación de claves que aplica miles de iteraciones de hash con sal aleatoria para proteger las contraseñas contra ataques de fuerza bruta.
- **Refresh Token:** Token de seguridad de larga duración emitido por Google OAuth2 que permite a la aplicación renovar credenciales de acceso de forma transparente en segundo plano.
- **Slug:** Versión textual simplificada de un nombre, en minúsculas y separada por guiones, apta para URLs e identificadores (ej. `el-rinconcito-de-emiliano`).
- **Task Action:** Bloque estructurado JSON delimitado que emite el modelo de lenguaje de Pepito IA para instruir al backend la creación de tareas en la base de datos.

---

## 25. INFORMACIÓN FALTANTE Y PREGUNTAS ABIERTAS

Para asegurar absoluta transparencia y evitar que futuras IAs o ingenieros de software asuman premisas no verificables en el código, se detallan a continuación los aspectos no determinables directamente desde el repositorio, agrupados en preguntas de producto y de operación:

### 25.1 Preguntas abiertas de Producto y Experiencia de Usuario
1. **Alcance Multitenant vs. Socia Única:** Aunque el esquema relacional incorpora `user_id` en las entidades `projects`, `tasks` y `chat_conversations` (diseño preparado conceptualmente para múltiples usuarios), las vistas actuales y el seed inicial están diseñados exclusivamente para Marcia Guzmán. *Pregunta abierta: ¿La plataforma se abrirá a futuro para que otros socios comunitarios de la red A+S del CFT Maule gestionen sus propios emprendimientos con aislamiento total e interfaces independientes, o permanecerá como una herramienta monousuario dedicada para Marcia?*
2. **Control de Insumos y Gestión de Inventario:** El sistema gestiona tareas operativas con checklist, pero los tres emprendimientos manejan stock físico (repostería en *El Rinconcito de Emiliano*, maceteros/plantas en *Tierra de Bichos*, insumos/parches de inflables en *Gigantos Juegos*). *Pregunta abierta: ¿Se contempla a futuro un módulo ligero de materias primas o inventario vinculado a las tareas (ej. descontar ingredientes al completar una tarea de cocina)?*
3. **Ciclo de Vida y Estados Adicionales de Tareas:** Actualmente existen tres estados: `pendiente`, `en_progreso` y `completada`. *Pregunta abierta: ¿Requiere la usuaria estados adicionales como 'cancelada', 'en espera de insumos/cliente' o 'archivada' para no mezclar tareas históricas con las tareas activas?*
4. **Notificaciones Proactivas y Canales Externos (WhatsApp / Telegram):** Si bien existe integración con Google Calendar, no se cuenta con canales de mensajería proactiva directa. *Pregunta abierta: ¿Se prevé integrar notificaciones por WhatsApp Business API o Telegram bot para enviar a Marcia un resumen matutino automático de sus tareas del día sin necesidad de que ingrese a la web?*
5. **Informes y Exportación Documental:** No existen endpoints ni vistas para exportar datos. *Pregunta abierta: ¿Marcia o los tutores de A+S requieren exportar reportes mensuales en PDF o Excel/CSV sobre tareas completadas y horas invertidas para justificación de proyectos, subsidios (ej. Sercotec/Fosis) o análisis de productividad?*
6. **Evolución a Progressive Web App (PWA):** La interfaz móvil actual se basa en navegador web con Bootstrap Offcanvas. *Pregunta abierta: ¿Se planifica convertir la web en una PWA (con Service Workers y manifest.json) para que Marcia pueda instalarla como aplicación nativa en su teléfono Android/iOS y consultar tareas sin conexión en zonas rurales con baja cobertura?*

### 25.2 Preguntas abiertas de Operación, Seguridad e Infraestructura
7. **Topología Cloud Implementada y Futuro Dominio Institucional:** La plataforma se encuentra operando exitosamente en producción bajo arquitectura PaaS en **Render** (servicio web `gestor-pepito`, región Virginia `us-east`, URL pública activa `https://gestor-pepito.onrender.com`) conectada a un clúster serverless en **TiDB Cloud** (AWS `us-east-1`, puerto 4000, TLS 1.2+ obligatorio). *Pregunta abierta: ¿La aplicación residirá permanentemente en el nivel gratuito de Render + TiDB Cloud o la institución CFT Maule asignará un dominio corporativo institucional (ej. `gestorpepito.cftmaule.cl`) con certificados gestionados y plan de cómputo dedicado para evitar el spin-down de 50 segundos tras inactividad?*
8. **Persistencia y Almacenamiento de Multimedia (Avatares - Resuelto):** Este desafío técnico fue **100% resuelto y desplegado en producción**. En lugar de depender del sistema de archivos local (`app/static/uploads/avatars/`) —el cual es efímero en Render y se reinicia periódicamente—, se implementó la codificación de las imágenes (hasta 2 MB) en Data URI Base64 (`data:image/<tipo>;base64,...`) persistidas directamente en la columna `avatar_url` de la tabla `users` mediante la migración `0002_avatar_data_url.py` y el ajuste en producción `ALTER TABLE users MODIFY COLUMN avatar_url LONGTEXT NULL;`. Esto asegura disponibilidad perpetua de la foto de perfil sin requerir volúmenes de disco persistente ni servicios de pago de almacenamiento en la nube (AWS S3 / Cloudflare R2).
9. **Políticas y Automatización de Respaldos de Base de Datos:** No se hallaron scripts de backup programado (`mysqldump` o snapshots de TiDB). *Pregunta abierta: ¿Cuál será la periodicidad, política de retención y ubicación de almacenamiento secundario para los respaldos de la base de datos de producción?*
10. **Verificación y Ciclo de Vida de Credenciales Google OAuth2:** Las credenciales de Google OAuth2 en modo 'En desarrollo / Testing' tienen la restricción de que los `refresh_token` expiran a los 7 días y solo permiten usuarios registrados manualmente en Google Cloud Console. *Pregunta abierta: ¿Se gestionará la verificación formal de la pantalla de consentimiento de Google Cloud para pasar a estado 'En producción' y asegurar tokens de actualización sin fecha de caducidad semanal?*
11. **Monitoreo, Trazabilidad y Observabilidad:** En el código se registran logs a nivel de consola (`logging`), pero no hay integración con plataformas de telemetría de errores (como Sentry, Datadog o Logtail). *Pregunta abierta: ¿Se integrará monitoreo automatizado de excepciones para alertar a los desarrolladores ante caídas de la API de Groq o fallos de conexión en producción?*
12. **Parametrización de Contraseñas Semilla:** Actualmente `app/seed.py` define la clave inicial mediante un string hardcodeado en la llamada a `user.set_password(...)`. *Pregunta abierta: ¿Se aprobará refactorizar `app/seed.py` para requerir una variable de entorno `SEED_USER_PASSWORD` antes de publicar el repositorio en entornos productivos abiertos?*

---

## 26. APÉNDICES Y REFERENCIAS RÁPIDAS

### 26.1 Catálogo completo de los 24 íconos de emprendimientos (`app/blueprints/projects.py`)

| ID de Bootstrap Icons | Etiqueta en Español | Rubro Típico de Aplicación |
| :--- | :--- | :--- |
| `bi-cup-hot-fill` | Gastronomía | Cafetería, alimentos preparados, desayunos |
| `bi-cake2-fill` | Repostería | Tortas, pasteles, repostería casera |
| `bi-flower1` | Plantas / Bichos | Suculentas, jardinería, terrarios, naturaleza |
| `bi-tree-fill` | Naturaleza | Viveros, ecología, productos forestales |
| `bi-balloon-fill` | Fiesta / Eventos | Decoración, animación infantil, cumpleaños |
| `bi-controller` | Juegos | Videojuegos, arriendo de entretenimiento |
| `bi-shop` | Tienda | Comercio local, almacén, minimarket |
| `bi-cart-fill` | Ventas | Venta de abarrotes, insumos, retail |
| `bi-briefcase-fill` | Negocio | Servicios profesionales, asesorías, consultoría |
| `bi-gift-fill` | Regalos | Cajas sorpresa, presentes personalizados |
| `bi-heart-fill` | Bienestar | Cosmética natural, masajes, salud |
| `bi-star-fill` | Destacado | Productos premium, ofertas destacadas |
| `bi-house-heart-fill` | Hogar | Decoración de interiores, artículos del hogar |
| `bi-truck` | Reparto | Envíos a domicilio, fletes, distribución |
| `bi-book-fill` | Educación | Talleres, capacitación, clases |
| `bi-tools` | Taller | Reparaciones, manufactura, artesanía |
| `bi-camera-fill` | Fotografía | Cobertura de eventos, sesiones fotográficas |
| `bi-music-note-beamed` | Música | Sonido para eventos, DJs, producción |
| `bi-trophy-fill` | Deporte | Entrenamientos, torneos, actividad física |
| `bi-palette-fill` | Arte / Diseño | Diseño gráfico, pintura, papelería creativa |
| `bi-lightbulb-fill` | Ideas | Innovación, proyectos en incubación |
| `bi-gem` | Premium | Joyería, productos exclusivos |
| `bi-megaphone-fill` | Difusión | Publicidad, marketing digital, redes sociales |
| `bi-rocket-takeoff-fill` | Innovación | Emprendimiento general, lanzamientos |

### 26.2 Especificación técnica de los 5 temas visuales (`app/static/css/style.css`)

| ID del Tema | Nombre Visible | Fondo Sidebar (`--sidebar-bg`) | Color Acento (`--sidebar-accent`) | Fondo Principal (`--main-bg`) | Concepto de Diseño |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `default` | Corporativo | `#111827` (Gris 900) | `#6366F1` (Índigo) | `#F3F4F6` (Gris 100) | Enfoque sobrio profesional de alto contraste. |
| `ocean` | Océano | `#0B192C` (Azul Marino) | `#0284C7` (Cian 600) | `#F0F9FF` (Azul 50) | Tonos frescos inspirados en agua y tranquilidad. |
| `forest` | Bosque | `#06281E` (Verde Bosque) | `#059669` (Esmeralda 600) | `#ECFDF5` (Esmeralda 50) | Tonos naturales pensados para Tierra de Bichos. |
| `sunset` | Atardecer | `#2A120A` (Terracota Oscuro) | `#EA580C` (Naranja 600) | `#FFF7ED` (Naranja 50) | Tonos cálidos y acogedores gastronómicos. |
| `emprendedora` | Emprendedora | `#240B4C` (Púrpura Oscuro) | `#DB2777` (Rosa/Magenta 600) | `#FDF4FF` (Fucsia 50) | Paleta vibrante y creativa asignada a Marcia en el seed. |

### 26.3 Fragmentos de código representativos

#### Regla de Borrado Seguro de Proyectos (`app/blueprints/projects.py` líneas 300-315)
```python
@projects_bp.route("/<int:project_id>/delete", methods=["POST"])
@login_required
def delete_project(project_id: int):
    project = get_accessible_project_or_404(project_id, current_user.id)
    task_count = project.tasks.count()

    if task_count > 0:
        flash(
            f"No se puede eliminar '{project.name}' porque tiene {task_count} tarea(s) asociada(s). "
            "Elimina o reasigna sus tareas primero para evitar pérdida accidental de información.",
            "danger",
        )
        return redirect(url_for("projects.list_projects"))

    project_name = project.name
    db.session.delete(project)
    db.session.commit()
    flash(f"Emprendimiento '{project_name}' eliminado correctamente.", "info")
    return redirect(url_for("projects.list_projects"))
```

#### Protocolo de Creación de Tareas por IA (`app/services/groq_service.py` líneas 366-374)
```python
# Extracto de las instrucciones del sistema enviadas a Groq:
"""
PROTOCOLO PARA CREAR TAREAS EN BASE DE DATOS:
- SOLO cuando la usuaria pida de forma explícita crear, agregar, anotar, registrar o agendar una tarea:
```task_action
{"action": "create_task", "project_id": <ID_NUMERICO_DEL_PROYECTO>, "title": "<TITULO_BREVE_Y_CLARO>", "priority": "baja|media|alta|urgente", "due_date": "YYYY-MM-DD o YYYY-MM-DDTHH:MM o null", "description": "<DETALLE_OPCIONAL>"}
```
"""
```

---

## CHECKLIST DE COBERTURA DOCUMENTAL

| Sección Obligatoria | Estado de Cobertura | Justificación / Evidencia en el Documento |
| :--- | :---: | :--- |
| **0. Índice general** | **Completo** | Índice jerárquico estructurado con enlaces a las 26 secciones. |
| **1. Resumen ejecutivo** | **Completo** | Contiene resumen en 1 frase, en 1 párrafo y extendido en 1 página. |
| **2. Contexto y propósito** | **Completo** | Detalla el proyecto A+S CFT Maule, la socia Marcia Guzmán, sus 3 negocios y estado de madurez (desplegado y operativo en producción cloud: `https://gestor-pepito.onrender.com`). |
| **3. Stack tecnológico** | **Completo** | Detalla versiones exactas de `requirements.txt`, soporte TLS para TiDB Cloud y rol de cada librería en el software. |
| **4. Estructura del proyecto** | **Completo** | Árbol completo comentado con responsabilidades individuales por carpeta y archivo. |
| **5. Arquitectura** | **Completo** | Explica Application Factory, Blueprints y Servicios con 4 diagramas Mermaid (arquitectura en Render+TiDB, componentes y 3 de secuencia). |
| **6. Módulos y componentes** | **Completo** | Detalle técnico exhaustivo de los 7 blueprints, 3 servicios, modelos, extensiones y seed. |
| **7. Funcionalidades (catálogo)** | **Completo** | Matriz con 28 funcionalidades documentadas con ID, precondiciones, flujo, casos límite y archivos. |
| **8. Flujos de usuario paso a paso** | **Completo** | 6 flujos descritos paso a paso desde la experiencia del usuario (base para manual de usuario). |
| **9. Interfaz de usuario** | **Completo** | Documenta las 11 pantallas/vistas, componentes Desktop y Mobile Offcanvas y modales. |
| **10. Modelo de datos** | **Completo** | Tablas, campos, tipos SQL, claves, relaciones, diagrama ER Mermaid, migraciones (0001 y 0002 avatar Data URI en LONGTEXT) y seed. |
| **11. API y endpoints** | **Completo** | Catálogo exhaustivo de todos los endpoints HTTP y AJAX con métodos, parámetros y ejemplos JSON. |
| **12. Lógica de negocio y reglas** | **Completo** | 8 reglas documentadas: borrado seguro, prioridades, checklist AJAX, parseo de fechas, prompts, Google Calendar. |
| **13. Autenticación y seguridad** | **Completo** | PBKDF2-SHA256, Flask-Login, control de acceso por `user_id`, validación de avatares y mitigación de stacking context. |
| **14. Integraciones externas** | **Completo** | Especifica APIs de Groq Cloud, Google Calendar OAuth2 y Google Gemini. |
| **15. Configuración y variables** | **Completo** | Tabla con las **18 variables de entorno**, tipos, obligatoriedad, defaults, coherencia de puertos, variables en Render y ejemplos. |
| **16. Instalación y despliegue** | **Completo** | Comandos paso a paso para entorno virtual, MySQL, migraciones, seed y arquitectura implementada en Render + TiDB Cloud con mitigación de entorno efímero. |
| **17. Dependencias** | **Completo** | Análisis de dependencias directas de `requirements.txt` y seguridad. |
| **18. Pruebas y calidad** | **Parcial** | El repositorio no cuenta actualmente con suite de tests automatizados (`pytest`/`unittest`) ni linters en CI; la sección documenta este diagnóstico real y detalla la estrategia y comandos recomendados para testing futuro. |
| **19. Manejo de errores y logs** | **Completo** | Estrategia de degradación elegante, sanitización de credenciales y logging. |
| **20. Rendimiento y escalabilidad** | **Parcial** | No se han ejecutado pruebas de estrés, benchmarking ni profiling formal en producción; la sección documenta los límites conocidos de contexto en tokens, optimizaciones estructurales (lazy loading, consultas agregadas) y cuellos de botella potenciales deducibles del código. |
| **21. Estado del proyecto** | **Completo** | Comparativa de las 6 fases de `Agent.md` más Fase 7 de Despliegue en Producción Cloud (todas 100% implementadas) y deuda técnica real. |
| **22. Material para presentaciones** | **Completo** | Pitch, diferenciadores, métricas del código, demo paso a paso y mensajes para públicos técnico y no técnico. |
| **23. Material para manual de usuario** | **Completo** | Prerrequisitos, primeros pasos, FAQ, tabla de solución de errores, lista de 12 capturas de pantalla sugeridas y catálogo completo de textos literales de mensajes flash y errores. |
| **24. Glosario** | **Completo** | Definición de 14 términos clave del dominio y la tecnología. |
| **25. Información faltante** | **Completo** | Lista ampliada de 12 preguntas abiertas divididas en Producto/UX (6) y Operación/Seguridad/Infraestructura (6). |
| **26. Apéndices** | **Completo** | Tablas completas de los 24 íconos, especificación cromática de los 5 temas y código representativo. |
