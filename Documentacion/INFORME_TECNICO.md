# 📄 INFORME TÉCNICO DE INGENIERÍA DE SOFTWARE
## Sistema Web de Gestión y Productividad Multinegocio "Gestor Pepito"

---

### Metadatos del Documento
- **Título del Proyecto:** Gestor Pepito — Plataforma Integral de Organización y Productividad Multinegocio
- **Contexto Institucional:** Proyecto Integrador de Aprendizaje más Servicio (A+S) — CFT Estatal de la Región del Maule
- **Carrera / Especialidad:** Técnico de Nivel Superior en Computación e Informática
- **Socia Comunitaria Beneficiaria:** Marcia Guzmán (Microempresaria maulina)
- **Emprendimientos Vinculados:** *El Rinconcito de Emiliano*, *Tierra de Bichos*, *Gigantos Juegos*
- **Versión del Sistema:** 1.0.0 (Release Estable para Producción)
- **Fecha de Emisión:** Noviembre 2026
- **Clasificación del Documento:** Informe Técnico de Arquitectura, Especificación y Entrega de Software

---

## 📑 ÍNDICE GENERAL

1. [Resumen Ejecutivo (Abstract)](#1-resumen-ejecutivo-abstract)
2. [Introducción, Contexto y Justificación del Proyecto](#2-introducción-contexto-y-justificación-del-proyecto)
   - 2.1 Marco Institucional y Metodología A+S
   - 2.2 Diagnóstico del Problema y Realidad Operativa
   - 2.3 Objetivos del Proyecto (General y Específicos)
   - 2.4 Alcance y Limitaciones Técnicas
3. [Especificación de Requerimientos del Sistema](#3-especificación-de-requerimientos-del-sistema)
   - 3.1 Requerimientos Funcionales (RF)
   - 3.2 Requerimientos No Funcionales (RNF)
   - 3.3 Restricciones de Arquitectura y Tecnologías
4. [Stack Tecnológico y Dependencias de Producción](#4-stack-tecnológico-y-dependencias-de-producción)
   - 4.1 Tecnologías del Servidor y Persistencia
   - 4.2 Inteligencia Artificial y Servicios en la Nube
   - 4.3 Tecnologías del Cliente y Experiencia de Usuario
   - 4.4 Matriz de Dependencias de Producción
5. [Arquitectura del Software y Patrones de Diseño](#5-arquitectura-del-software-y-patrones-de-diseño)
   - 5.1 Patrones Arquitectónicos Centrales
   - 5.2 Estructura de Directorios y Modularización
   - 5.3 Diagrama de Arquitectura Global del Sistema (Mermaid)
   - 5.4 Diagrama de Componentes de Software (Mermaid)
   - 5.5 Diagramas de Secuencia de Procesos Clave (Mermaid)
6. [Modelo de Datos y Persistencia Relacional](#6-modelo-de-datos-y-persistencia-relacional)
   - 6.1 Motor de Base de Datos y Parámetros de Conexión
   - 6.2 Diccionario de Datos y Especificación de Tablas
   - 6.3 Diagrama Entidad-Relación (Mermaid)
   - 6.4 Reglas de Integridad Referencial y Borrado Seguro
   - 6.5 Versionamiento de Esquema con Flask-Migrate y Datos Semilla
7. [Diseño Detallado de Módulos y Servicios del Dominio](#7-diseño-detallado-de-módulos-y-servicios-del-dominio)
   - 7.1 Módulos Controladores (Blueprints)
   - 7.2 Servicio de Asistencia Inteligente con Groq (`GroqService`)
   - 7.3 Servicio de Integración con Google Calendar (`GoogleCalendarService`)
   - 7.4 Servicio Alternativo de IA Gemini (`GeminiService`)
8. [Catálogo de Endpoints y Especificación de Rutas HTTP](#8-catálogo-de-endpoints-y-especificación-de-rutas-http)
9. [Seguridad, Criptografía y Control de Acceso](#9-seguridad-criptografía-y-control-de-acceso)
   - 9.1 Mecanismos de Autenticación y Gestión de Sesiones
   - 9.2 Aislamiento de Datos por Tenant (`user_id`)
   - 9.3 Mitigación de Vulnerabilidades Web (OWASP Top 10)
   - 9.4 Tratamiento Seguro de Secretos y Sanitización de Logs
10. [Diseño de Interfaz de Usuario y Accesibilidad](#10-diseño-de-interfaz-de-usuario-y-accesibilidad)
    - 10.1 Estrategia Mobile-First y Adaptabilidad Offcanvas
    - 10.2 Sistema de 5 Temas Cromáticos Dinámicos
    - 10.3 Catálogo de Íconos y Mapeo de Compatibilidad
11. [Entorno de Despliegue, Infraestructura y Operaciones](#11-entorno-de-despliegue-infraestructura-y-operaciones)
    - 11.1 Configuración de Variables de Entorno (`.env`)
    - 11.2 Procedimiento de Instalación y Despliegue en Servidor
    - 11.3 Topología Cloud en Producción (Render + TiDB Serverless)
12. [Aseguramiento de Calidad y Validación de Flujos](#12-aseguramiento-de-calidad-y-validación-de-flujos)
    - 12.1 Matriz de Casos de Prueba Verificados
    - 12.2 Registro de Bugs Resueltos Durante el Ciclo de Vida
13. [Estado de Madurez, Deuda Técnica y Trabajo Futuro](#13-estado-de-madurez-deuda-técnica-y-trabajo-futuro)
14. [Conclusiones y Recomendaciones de Ingeniería](#14-conclusiones-y-recomendaciones-de-ingeniería)

---

## 1. RESUMEN EJECUTIVO (ABSTRACT)

El presente informe técnico expone la arquitectura, diseño, implementación y puesta en producción de **Gestor Pepito**, una solución de software web desarrollada en el marco del Proyecto Integrador Aprendizaje más Servicio (A+S) del **Centro de Formación Técnica Estatal del Maule (CFT Maule)**. La plataforma fue concebida y adaptada para dar respuesta a la problemática operativa de la socia comunitaria **Marcia Guzmán**, emprendedora maulina que actualmente dedica su actividad profesional por completo a la gestión de sus proyectos propios tras haberse desvinculado de la docencia. Marcia administra bajo su responsabilidad personal tres iniciativas de distinta naturaleza, escala y antigüedad: *El Rinconcito de Emiliano* (tienda comercial consolidada de venta de productos, iniciada en 2016 y operada como persona natural), *Tierra de Bichos* (proyecto educativo-recreativo inaugurado en el verano de 2026, enfocado en el mundo de los insectos con esculturas a escala y actividades educativas) y *Gigantos Juegos* (unidad de reciente creación dedicada al arriendo itinerante de juegos gigantes de madera para celebraciones, empresas y colegios). Estas dos últimas unidades operan y se facturan conjuntamente bajo la sociedad **Emijuedu SpA**, conviviendo con la estructura de persona natural de la tienda.

El sistema fue construido siguiendo los principios de alta cohesión, bajo acoplamiento y economía de recursos, basándose íntegramente en el stack de **Python 3.11 / Flask 3.0**, renderizado del lado del servidor (SSR) mediante **Jinja2**, persistencia relacional en **MySQL 8.0 / TiDB Serverless** gestionada por **Flask-SQLAlchemy**, y una interfaz responsiva construida con **Bootstrap 5.3** y **JavaScript nativo**. El diseño prohíbe deliberadamente frameworks SPA pesados (como React o Next.js) y frameworks de utilidad CSS complejos (como Tailwind CSS), garantizando compatibilidad inmediata en dispositivos móviles de gama baja y media.

Entre sus innovaciones técnicas destacan:
1. **Un modelo multinegocio categorizado:** Segmentación visual y analítica de tareas mediante paletas cromáticas diferenciadas, catálogo de 24 íconos vectoriales y una estricta directriz de borrado seguro a nivel de controlador que previene la pérdida de historial operativo.
2. **Desglose de tareas con reactividad asíncrona:** Checklists de subtareas con alternancia de estado en tiempo real vía `fetch()` AJAX, cálculo porcentual dinámico de avance y persistencia ordenada (`sort_order`).
3. **Asistente conversacional contextual con ejecución de acciones (Pepito IA):** Motor impulsado por la API de inferencia ultrarrápida de **Groq Cloud** (`openai/gpt-oss-20b`, con fallback a `openai/gpt-oss-120b` y `qwen/qwen3.8-27b`), que recibe el contexto vivo de la base de datos e interpreta lenguaje natural para generar bloques estructurados `task_action`, insertando tareas directamente en MySQL sin intervención manual de formularios.
4. **Sincronización bidireccional con Google Calendar:** Implementación de flujo de consentimiento OAuth2 con alcance offline (`access_type='offline'`, `prompt='consent'`), almacenamiento seguro de `refresh_token` y sincronización idempotente de compromisos en la agenda móvil de la usuaria.
5. **Personalización persistente de entorno:** Sistema de 5 temas de color accesibles inyectados mediante variables CSS (`data-theme`) y almacenamiento de imagen de perfil optimizada en Base64 directamente en base de datos.

El proyecto se encuentra en estado de producción estable (v1.0.0), verificado tanto en entornos locales macOS/Linux como en infraestructura cloud distribuida.

---

## 2. INTRODUCCIÓN, CONTEXTO Y JUSTIFICACIÓN DEL PROYECTO

### 2.1 Marco Institucional y Metodología A+S
La metodología de **Aprendizaje más Servicio (A+S)** aplicada en el CFT Maule promueve la formación técnica integral mediante la resolución de problemas reales planteados por actores sociales y productivos de la región. En lugar de desarrollar simulaciones académicas genéricas, los estudiantes asumen el rol de consultores e ingenieros de software frente a un socio comunitario concreto, levantando requerimientos reales, implementando código funcional y realizando entregables verificados en producción.

### 2.2 Contexto Amplio de la Socia Comunitaria y Diagnóstico Operativo

#### 2.2.1 Perfil y Trayectoria de la Socia Comunitaria
**Marcia Guzmán** es una emprendedora que actualmente dedica su actividad profesional por completo a la gestión de sus proyectos propios, tras haberse desvinculado de la docencia. Su trayectoria como emprendedora combina tres iniciativas de distinta naturaleza, escala y antigüedad, que hoy conviven bajo su administración personal directa (apoyada únicamente de forma puntual por terceros).

#### 2.2.2 Caracterización Detallada de las Unidades de Negocio
1. **El Rinconcito de Emiliano:**
   - **Naturaleza y Rubro:** Tienda comercial de venta de productos.
   - **Antigüedad y Trayectoria:** Iniciada el año 2016, a raíz del nacimiento de su hijo mayor, Emiliano. Comenzó como un emprendimiento pequeño y ha crecido de manera sostenida hasta convertirse en un negocio consolidado y reconocido en su rubro.
   - **Régimen Administrativo:** Opera bajo el RUT de la propia Marcia, es decir, como persona natural, y no forma parte de la sociedad Emijuedu SpA.
   - **Desafíos Operativos:** Gestión de inventario de productos, abastecimiento, control de pedidos y atención en tienda.
2. **Tierra de Bichos:**
   - **Naturaleza y Rubro:** Proyecto educativo-recreativo y de divulgación de la naturaleza (atención de público, experiencias interactivas y museo/atractivo turístico al aire libre).
   - **Antigüedad y Trayectoria:** Inaugurado en el verano de 2026, tras un proceso de gestación y planificación que tomó varios años antes de concretarse formalmente.
   - **Propuesta de Valor:** Ofrece una experiencia inmersiva centrada en el mundo de los insectos, combinando elementos artísticos (esculturas a escala) con actividades pedagógicas y recreativas orientadas a público familiar e institucional (visitas guiadas de colegios).
   - **Etapa Actual:** Se encuentra actualmente en una etapa de expansión y mejora continua de su propuesta, orientada a renovar la experiencia para aquellos visitantes y comunidades escolares que ya conocieron la primera versión del recinto.
3. **Gigantos Juegos:**
   - **Naturaleza y Rubro:** Unidad de servicio dedicada al arriendo itinerante de juegos gigantes de madera para celebraciones, cumpleaños, eventos corporativos de empresas y actividades en colegios.
   - **Antigüedad y Trayectoria:** Unidad de negocio de reciente creación (con apenas un mes de funcionamiento y difusión pública al momento del diagnóstico).
   - **Etapa Actual y Desafío Inmediato:** Al ser un proyecto nuevo, Marcia señala explícitamente que el catálogo de productos aún se encuentra incompleto y que trabaja activamente en su actualización y estandarización, motivada por solicitudes concretas de clientes institucionales (por ejemplo, colegios) que requieren examinar el catálogo antes de contratar el servicio.

#### 2.2.3 Estructura Legal y Administrativa Dual
Un factor fundamental para el diagnóstico y el diseño de la arquitectura del sistema radica en la coexistencia de dos figuras jurídicas y tributarias distintas bajo la administración de Marcia:
- **Sociedad Emijuedu SpA:** Agrupa, opera y factura comercialmente las actividades de *Tierra de Bichos* y *Gigantos Juegos*.
- **Persona Natural (RUT Personal de Marcia Guzmán):** Sustenta formalmente las operaciones y ventas de la tienda comercial *El Rinconcito de Emiliano*.

Esta diferencia formal entre unidades (una persona natural independiente y una sociedad por acciones SpA que agrupa dos marcas comerciales) es de vital relevancia para el diseño presente y futuro de las herramientas de gestión, ya que establece la necesidad de contemplar registros, flujos de facturación, tareas de rendición y reportes segmentados según la persona jurídica responsable.

#### 2.2.4 Lectura General para el Diagnóstico y Problemática Operativa
De la información recogida en terreno se desprende que Marcia administra sola (o con apoyo puntual de terceros) tres emprendimientos con **lógicas de negocio radicalmente distintas**:
1. **Venta de productos:** Modelo transaccional y comercial de tienda física/virtual (*El Rinconcito de Emiliano*).
2. **Atención de público y vivencias:** Modelo de atracción turística, visitas grupales y experiencias educativas por agenda (*Tierra de Bichos*).
3. **Arriendo de servicios para eventos:** Modelo de cotización, reserva de fechas, traslado logístico y montaje de juegos gigantes de madera (*Gigantos Juegos*).

En este escenario convivían indicios claros de una urgente necesidad de organización y centralización de la gestión:
- **Catálogos de productos incompletos o desactualizados:** Especialmente en *Gigantos Juegos*, donde la demanda de colegios exige fichas estructuradas que la socia no alcanzaba a redactar por falta de tiempo operativo.
- **Múltiples frentes simultáneos gestionados por una sola persona:** Sobrecarga cognitiva severa al tener que supervisar simultáneamente inventarios de tienda, agendas de colegios y traslados de juegos de madera.
- **Convivencia de dos estructuras administrativas (persona natural y SpA):** Riesgo de cruce de compromisos legales, fiscales y de proveedores entre las distintas personerías.
- **Desincronización de compromisos:** Dificultad para coordinar fechas de entrega, reservas de juegos y visitas escolares en una sola agenda integrada con Google Calendar.

### 2.3 Objetivos del Proyecto

#### Objetivo General
Desarrollar, desplegar y validar una plataforma web integral de gestión operativa y productividad multinegocio que centralice tareas, proyectos, agenda y asistencia inteligente, permitiendo a la socia comunitaria optimizar sus tiempos de trabajo y evitar el incumplimiento de plazos comerciales.

#### Objetivos Específicos
1. Diseñar una base de datos relacional normalizada capaz de modelar emprendimientos, tareas jerárquicas con subtareas, conversaciones de chat y credenciales de servicios externos.
2. Desarrollar un backend modular bajo Python y Flask aplicando el patrón Application Factory y arquitectura de Blueprints.
3. Construir una interfaz web accesible, limpia y responsiva (Mobile-First) con compatibilidad total para navegadores móviles mediante el componente *Offcanvas*.
4. Integrar un asistente inteligente basado en modelos de lenguaje avanzados (LLM) que proporcione orientación de priorización e interactúe directamente con la base de datos creando tareas mediante comandos naturales.
5. Implementar el protocolo de autorización OAuth2 de Google para la sincronización automática de tareas con fecha de vencimiento hacia Google Calendar.
6. Aplicar buenas prácticas de ingeniería de software en seguridad, manejo de secretos, sanitización de entradas, migraciones controladas de esquemas y documentación técnica formal.

### 2.4 Alcance y Limitaciones Técnicas
- **Alcance Operativo:** El sistema administra exclusivamente tareas, listas de chequeo, agenda y consultas contextuales de los tres negocios de la socia. Incluye panel de control gerencial con KPIs en tiempo real.
- **Límites del Sistema:** La plataforma no contempla módulos de facturación electrónica tributaria (SII), control contable financiero de doble partida, ni pasarela de pagos en línea para clientes finales. Estas funciones corresponden a etapas posteriores de escalamiento comercial.

---

## 3. ESPECIFICACIÓN DE REQUERIMIENTOS DEL SISTEMA

### 3.1 Requerimientos Funcionales (RF)

| Código | Nombre del Requerimiento | Descripción Técnica |
| :--- | :--- | :--- |
| **RF-01** | Autenticación y Cierre de Sesión | Registro de usuario, inicio de sesión mediante credenciales seguras (email/password) y cierre de sesión con invalidación de cookies de sesión mediante Flask-Login. |
| **RF-02** | Panel de Control (Dashboard) | Cálculo y renderizado en tiempo real de métricas operativas (tareas pendientes, en progreso, urgentes para hoy y completadas), resumen por emprendimiento y lista de próximas urgencias. |
| **RF-03** | Gestión de Emprendimientos (CRUD) | Creación, lectura, edición de negocios con asignación de nombre, slug único, color hexadecimal, descripción y selección de ícono representativo desde un catálogo curado. |
| **RF-04** | Regla de Borrado Seguro de Proyectos | Bloqueo preventivo a nivel de controlador para la eliminación de proyectos si poseen al menos una tarea vinculada (`tasks.count() > 0`), retornando una advertencia informativa y evitando borrados accidentales en cascada. |
| **RF-05** | Gestión de Tareas | Creación, edición, actualización de estado (`pendiente`, `en_progreso`, `completada`), asignación de prioridad (`baja`, `media`, `alta`, `urgente`), fecha límite (`due_date`) y eliminación de tareas. |
| **RF-06** | Checklists Dinámicos de Subtareas | Adición y reordenamiento ordinal de subtareas en formularios de tarea; alternancia de estado completado vía peticiones asíncronas AJAX (`fetch()`) con cálculo instantáneo de porcentaje de avance en UI. |
| **RF-07** | Asistente Inteligente Pepito IA | Interfaz de mensajería interactiva con historial persistido; inyección dinámica del estado actual del negocio en el prompt del sistema; generación de respuestas operativas y detección de bloques `task_action` para persistencia automática de tareas. |
| **RF-08** | Integración con Google Calendar | Autorización OAuth2 offline mediante Google Identity; almacenamiento seguro de `refresh_token`; sincronización de tareas con fecha límite hacia el calendario de Google (`google_event_id`); reintento manual y desvinculación segura. |
| **RF-09** | Vista de Agenda Mensual | Renderizado de cuadrícula de calendario del mes en curso con navegación cronológica, filtrado visual mediante botones píldora por emprendimiento y listado resumen de eventos. |
| **RF-10** | Personalización Visual y Perfil | Selección y persistencia de 5 temas de interfaz (`default`, `ocean`, `forest`, `sunset`, `emprendedora`), actualización de nombre completo y carga de avatar optimizado en formato Data URI Base64. |

### 3.2 Requerimientos No Funcionales (RNF)

| Código | Categoría | Criterio de Aceptación y Medición |
| :--- | :--- | :--- |
| **RNF-01** | Rendimiento y Latencia | Tiempos de renderizado de servidor inferiores a 200 ms en consultas estándar. Inferencia del asistente IA con latencia de primer token inferior a 1.2 segundos mediante Groq Cloud. |
| **RNF-02** | Seguridad Criptográfica | Almacenamiento de contraseñas bajo algoritmo estándar `pbkdf2:sha256` con salt criptográfico automático. Sanitización completa de tokens sensibles en logs de servidor. |
| **RNF-03** | Portabilidad y Responsividad | Interfaz completamente adaptable a pantallas móviles (smartphones) de 360 px a 430 px de ancho sin desbordamiento horizontal (*scroll lateral*), utilizando componentes *Offcanvas* y grillas fluidas de Bootstrap 5. |
| **RNF-04** | Usabilidad y Accesibilidad | Ratios de contraste cromático superiores a 4.5:1 en textos e íconos principales en los 5 temas visuales disponibles, cumpliendo lineamientos WCAG 2.1 AA. |
| **RNF-05** | Disponibilidad y Confiabilidad | Persistencia garantizada con base de datos relacional compatible con transacciones ACID (MySQL 8.0 / InnoDB / TiDB Serverless). Tolerancia a fallos con fallback de modelos en llamadas de IA. |
| **RNF-06** | Mantenibilidad | Código fuente estructurado bajo Application Factory, controladores desacoplados en Blueprints, lógica externa encapsulada en la capa `app/services/` y migraciones declarativas con Alembic. |

### 3.3 Restricciones de Arquitectura y Tecnologías
De acuerdo con las especificaciones técnicas obligatorias del proyecto:
- **Prohibición de librerías SPA complejas:** No se permite la utilización de frameworks JavaScript reactivos cliente como React, Next.js, Vue o Svelte. La aplicación debe ser generada mediante **Server-Side Rendering (SSR)** con Jinja2 y JavaScript vainilla estricto.
- **Prohibición de Tailwind CSS:** La capa visual se gestiona mediante Bootstrap 5.3 y una hoja de estilos CSS3 centralizada (`style.css`) gobernada por variables de diseño.
- **Persistencia en MySQL:** Se descarta el uso de bases de datos embebidas (SQLite en producción) o soluciones NoSQL propietarias, exigiendo compatibilidad total con MySQL 8.0 y su conector nativo `PyMySQL`.

---

## 4. STACK TECNOLÓGICO Y DEPENDENCIAS DE PRODUCCIÓN

### 4.1 Tecnologías del Servidor y Persistencia
- **Python (v3.9 - v3.11+):** Lenguaje de programación base de alta legibilidad y robustez.
- **Flask (v3.0.3):** Microframework web de estándar industrial para arquitecturas monolíticas modulares. Proporciona enrutamiento de peticiones, gestión de contextos de aplicación y petición, y soporte para extensiones.
- **Werkzeug (v3.0.4):** Capa de abstracción WSGI que soporta a Flask. Provee utilidades críticas para sanitización de nombres de archivo (`secure_filename`) y hashing seguro de contraseñas (`generate_password_hash` / `check_password_hash`).
- **Flask-SQLAlchemy (v3.1.1):** Capa de mapeo objeto-relacional (ORM) que abstrae el dialecto SQL de MySQL a través de modelos declarativos de Python.
- **PyMySQL (v1.1.1) & cryptography (v43.0.1):** Conector de red puro en Python para el protocolo MySQL, con soporte para algoritmos de autenticación modernos (`caching_sha2_password`) y negociación TLS/SSL.
- **Flask-Migrate (v4.0.7) & Alembic:** Entorno de control de versiones y migraciones de esquema para la base de datos relacional.
- **Flask-Login (v0.6.3):** Gestor del ciclo de vida de sesiones de usuario mediante cookies firmadas criptográficamente.
- **Gunicorn (v22.0.0):** Servidor HTTP WSGI concurrente basado en el modelo pre-fork de procesos para entornos de producción.

### 4.2 Inteligencia Artificial y Servicios en la Nube
- **Groq Cloud API SDK (`groq >= 0.11.0`):** Plataforma de inferencia de ultrabaja latencia basada en chips LPU (Language Processing Units). Utiliza el modelo `openai/gpt-oss-20b` con fallbacks declarados en código a `openai/gpt-oss-120b` y `qwen/qwen3.8-27b`.
- **Google Calendar API v3 (`google-api-python-client v2.149.0`):** API REST para la creación, actualización y eliminación de eventos en el calendario personal de Google.
- **Google Auth OAuthlib (`google-auth-oauthlib v1.2.1` & `google-auth-httplib2 v0.2.0`):** Manejo seguro del flujo de autorización web OAuth 2.0 y refresco de tokens sin intervención del usuario.
- **Google Generative AI (`google-generativeai v0.8.3`):** SDK de Google Gemini, integrado como servicio de contingencia y compatibilidad histórica.

### 4.3 Tecnologías del Cliente y Experiencia de Usuario
- **HTML5 Semántico & Jinja2:** Generación estructurada de páginas web en el servidor, incorporando filtros propios como `project_icon`.
- **Bootstrap (v5.3.3):** Sistema de maquetación por rejilla (CSS Grid / Flexbox), componentes accesibles (Modales, Badges, Botones, Formularios) y navegación adaptativa con `offcanvas`.
- **Bootstrap Icons (v1.11.3):** Tipografía vectorial de íconos web (`bi-*`).
- **CSS3 Dinámico (`app/static/css/style.css`):** Arquitectura de diseño con variables CSS (`--sidebar-bg`, `--primary-accent`, `--card-bg`, etc.) que permiten el intercambio instantáneo de temas visuales mediante el atributo `data-theme` en la etiqueta `<html>`.
- **JavaScript Vainilla (`app/static/js/app.js`):** Script único cliente sin transpilación que orquesta:
  - Manejo dinámico de filas del checklist de subtareas en formularios de creación y edición.
  - Llamadas asíncronas con la API nativa `fetch()` para marcar subtareas sin recargar la página.
  - Sincronización visual reactiva al seleccionar temas de color.
  - Scroll automático del contenedor de mensajes del asistente Pepito IA y manejo de sugerencias tipo "píldora".

### 4.4 Matriz de Dependencias de Producción (`requirements.txt`)

```text
Flask==3.0.3
Flask-SQLAlchemy==3.1.1
Flask-Login==0.6.3
Flask-Migrate==4.0.7
Werkzeug==3.0.4
gunicorn==22.0.0
PyMySQL==1.1.1
cryptography==43.0.1
python-dotenv==1.0.1
groq>=0.11.0
google-generativeai==0.8.3
google-api-python-client==2.149.0
google-auth-httplib2==0.2.0
google-auth-oauthlib==1.2.1
```

---

## 5. ARQUITECTURA DEL SOFTWARE Y PATRONES DE DISEÑO

### 5.1 Patrones Arquitectónicos Centrales
1. **Application Factory (`create_app`):** Permite instanciar la aplicación Flask bajo demanda en lugar de recurrir a un objeto global estático. Facilita la inyección de configuraciones diferenciadas (`development`, `production`, `testing`) y la inicialización ordenada de extensiones.
2. **Modularización por Blueprints:** El sistema segmenta verticalmente sus dominios de negocio. Cada Blueprint (`auth`, `dashboard`, `projects`, `tasks`, `chat`, `calendar_bp`, `settings`) opera como un subcontrolador autocontenido con sus propias rutas y reglas de presentación.
3. **Capa de Servicios (Service Layer):** Se aísla la comunicación con servicios externos complejos (Groq Cloud API, Google Calendar OAuth2, Gemini) en el paquete `app/services/`. Los controladores invocan métodos de alto nivel (`groq_service.chat()`, `google_calendar_service.sync_task()`) sin lidiar con protocolos HTTP, serialización de cabeceras o manejo de reintentos.
4. **Server-Side Rendering con Hidratación Asíncrona Progresiva:** Jinja2 genera el 100% de la estructura HTML base para máxima velocidad de carga inicial en redes móviles. Las operaciones de micro-interacción (como el check de una subtarea) se hidrata mediante llamadas `fetch()` que devuelven JSON ligero.

### 5.2 Estructura de Directorios y Modularización

```text
gestor-pepito-flask/
├── Agent.md                         # Guía técnica original del asistente de desarrollo
├── MANUAL_DE_USUARIO.md             # Manual operativo para la socia comunitaria
├── PROJECT_KNOWLEDGE_BASE.md        # Base de conocimiento exhaustiva y maestra
├── INFORME_TECNICO.md               # Presente documento de ingeniería formal
├── requirements.txt                 # Dependencias versionadas de Python
├── run.py                           # Punto de entrada para desarrollo local
├── wsgi.py                          # Punto de entrada para servidores WSGI (Gunicorn)
├── .env.example                     # Plantilla documentada de variables de entorno
├── migrations/                      # Historial de versiones y migraciones de Alembic
│   ├── env.py
│   └── versions/                    # Scripts de migración de esquema
└── app/                             # Núcleo del software
    ├── __init__.py                  # Application Factory: create_app()
    ├── config.py                    # Configuración centralizada y parseo de variables
    ├── extensions.py                # Instancias de db, login_manager, migrate
    ├── models.py                    # Modelos relacionales ORM (User, Project, Task, etc.)
    ├── seed.py                      # Rutinas de datos iniciales (`flask seed`)
    ├── blueprints/                  # Controladores segmentados por dominio
    │   ├── auth.py                  # Autenticación, registro y sesiones
    │   ├── dashboard.py             # Resumen ejecutivo y métricas en vivo
    │   ├── projects.py              # CRUD de negocios con borrado seguro
    │   ├── tasks.py                 # Ciclo de vida de tareas y subtareas AJAX
    │   ├── chat.py                  # Interfaz con Pepito IA y acciones automáticas
    │   ├── calendar_bp.py           # Vista mensual y control de sincronización
    │   └── settings.py              # Ajustes de perfil, temas y avatar
    ├── services/                    # Capa de integraciones y lógica externa
    │   ├── groq_service.py          # Cliente Groq, fallbacks de LLM y parser JSON
    │   ├── google_calendar.py       # OAuth2 web flow y sincronización Calendar v3
    │   └── gemini_service.py        # Servicio de compatibilidad con Gemini
    ├── static/                      # Recursos web estáticos
    │   ├── css/
    │   │   └── style.css            # Hoja de estilos principal con variables de tema
    │   └── js/
    │       └── app.js               # Lógica interactiva cliente (AJAX, DOM, temas)
    └── templates/                   # Plantillas HTML en Jinja2
        ├── base.html                # Maquetación maestra, sidebar y navbar móvil
        ├── auth/                    # login.html, register.html
        ├── dashboard/               # index.html
        ├── projects/                # list.html, form.html
        ├── tasks/                   # list.html, form.html
        ├── chat/                    # index.html
        ├── calendar/                # index.html
        └── settings/                # index.html
```

### 5.3 Diagrama de Arquitectura Global del Sistema (Mermaid)

```mermaid
graph TD
    subgraph Cliente["Capa de Presentación (Frontend)"]
        Nav_Desktop["Vistas Desktop (Sidebar Fija)"]
        Nav_Mobile["Vistas Móviles (TopBar + Offcanvas)"]
        Client_JS["app.js (AJAX Checklist, Sugerencias Chat, Temas)"]
        Styles["style.css (5 Temas CSS) + Bootstrap 5.3.3"]
    end

    subgraph Servidor_Flask["Capa de Servidor y Controladores (Flask 3.0.3)"]
        App_Factory["Application Factory: create_app()"]
        App_Config["config.py & build_database_uri()"]
        
        subgraph Blueprints["Controladores Modulares (Blueprints)"]
            BP_Auth["auth (/auth)"]
            BP_Dash["dashboard (/)"]
            BP_Proj["projects (/projects)"]
            BP_Task["tasks (/tasks)"]
            BP_Chat["chat (/chat)"]
            BP_Cal["calendar (/calendar)"]
            BP_Set["settings (/settings)"]
        end
        
        Jinja_Filters["Filtros Jinja2 (project_icon)"]
        Auth_Guard["Flask-Login (@login_required)"]
    end

    subgraph Capa_Datos["Capa de Acceso a Datos y Servicios"]
        ORM_Models["Flask-SQLAlchemy Models\n(User, Project, Task, Subtask, Chat)"]
        Alembic_Mig["Flask-Migrate / Alembic"]
        
        subgraph Servicios_Dominio["Servicios Especializados (app/services)"]
            Svc_Groq["GroqService (Pepito IA + Actions)"]
            Svc_GCal["GoogleCalendarService (OAuth2 + v3)"]
            Svc_Gemini["GeminiService (Fallback Legado)"]
        end
    end

    subgraph Persistencia_Externa["Infraestructura y Servicios Externos"]
        DB_Relacional[("MySQL 8.0 / TiDB Serverless\n(InnoDB, PyMySQL + TLS)")]
        Ext_Groq["Groq Cloud API\n(LPU High Speed Ingestion)"]
        Ext_GCal["Google Calendar REST API v3\n(OAuth2 Token Exchange)"]
    end

    Cliente -->|Peticiones HTTP / HTTPS| Servidor_Flask
    Servidor_Flask --> Capa_Datos
    Capa_Datos --> Persistencia_Externa
```

### 5.4 Diagrama de Componentes de Software (Mermaid)

```mermaid
componentDiagram
    package "Capa de Presentación" {
        [Jinja2 Template Engine] as Jinja
        [Bootstrap 5 UI Suite] as BS5
        [Vanilla JS Engine app.js] as AppJS
    }

    package "Capa de Controladores" {
        [Authentication Blueprint] as BPAuth
        [Dashboard Blueprint] as BPDash
        [Projects Blueprint] as BPProj
        [Tasks Blueprint] as BPTask
        [Chat Blueprint] as BPChat
        [Calendar Blueprint] as BPCal
        [Settings Blueprint] as BPSet
    }

    package "Capa de Servicios" {
        [Groq Service] as SvcGroq
        [Google Calendar Service] as SvcCal
    }

    package "Capa de Persistencia" {
        [SQLAlchemy ORM Layer] as ORM
        database "MySQL Database" as MySQL
    }

    Jinja --> BPAuth
    Jinja --> BPDash
    Jinja --> BPProj
    Jinja --> BPTask
    Jinja --> BPChat
    Jinja --> BPCal
    Jinja --> BPSet

    AppJS ..> BPTask : fetch() Toggle Subtask
    AppJS ..> BPChat : Auto-scroll & Actions

    BPProj --> ORM : CRUD Proyectos (Safe Delete Check)
    BPTask --> ORM : CRUD Tareas y Subtareas
    BPTask ..> SvcCal : Sincronización automática de evento
    BPChat --> SvcGroq : Inferencia con contexto en vivo
    BPChat --> ORM : Inserción automática de TaskAction
    BPCal --> SvcCal : Sincronización manual / OAuth2
    BPSet --> ORM : Persistencia de tema y avatar

    ORM --> MySQL : Consultas parametrizadas
```

### 5.5 Diagramas de Secuencia de Procesos Clave (Mermaid)

#### Flujo 1: Creación Asistida de Tarea mediante Pepito IA (Acciones en BD)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Marcia Guzmán
    participant ChatUI as Navegador Web (/chat/)
    participant ChatBP as app/blueprints/chat.py
    participant GroqSvc as app/services/groq_service.py
    participant GroqAPI as Groq Cloud API
    participant DB as MySQL (tasks & subtasks)
    participant GCal as Google Calendar Service

    Usuario->>ChatUI: Escribe "Crea una tarea urgente para actualizar catálogo de juegos gigantes de madera mañana a las 10:00"
    ChatUI->>ChatBP: POST /chat/ (mensaje de texto)
    ChatBP->>DB: Guarda mensaje del usuario en chat_messages
    ChatBP->>DB: Consulta proyectos activos, conteo de tareas y contexto vivo
    ChatBP->>GroqSvc: chat(user_message, system_prompt_con_contexto)
    GroqSvc->>GroqAPI: Invocación con fallbacks (gpt-oss-20b)
    GroqAPI-->>GroqSvc: Respuesta con bloque estructurado ```task_action {...}```
    GroqSvc->>GroqSvc: Extrae y valida JSON de la acción
    GroqSvc-->>ChatBP: (Mensaje conversacional, Diccionario task_action)
    alt Contiene task_action válido
        ChatBP->>DB: Mapea proyecto por nombre o slug
        ChatBP->>DB: Inserta nueva Task en BD (priority='urgente', due_date=...)
        opt Usuario tiene Google Calendar conectado
            ChatBP->>GCal: create_task_event(task)
            GCal-->>ChatBP: google_event_id
            ChatBP->>DB: Actualiza google_event_id en Task
        end
    end
    ChatBP->>DB: Guarda respuesta de la IA en chat_messages
    ChatBP-->>ChatUI: Redirección / Renderizado de la conversación actualizada
    ChatUI-->>Usuario: Muestra mensaje de confirmación y badge de tarea creada
```

#### Flujo 2: Alternancia Asíncrona de Subtarea (AJAX sin recarga)

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Marcia Guzmán
    participant Checkbox as UI (tasks/form.html o list.html)
    participant AppJS as app.js (EventListener)
    participant TaskBP as app/blueprints/tasks.py
    participant DB as MySQL (subtasks table)

    Usuario->>Checkbox: Clic en checkbox de subtarea
    Checkbox->>AppJS: Dispara evento 'change'
    AppJS->>AppJS: Previene recarga y extrae subtarea_id
    AppJS->>TaskBP: fetch POST /tasks/subtask/<id>/toggle (X-Requested-With: XMLHttpRequest)
    TaskBP->>DB: Consulta Subtask por id
    TaskBP->>DB: Invierte estado: is_completed = not is_completed
    TaskBP->>DB: commit()
    TaskBP-->>AppJS: Respuesta HTTP 200 JSON: {"status": "success", "is_completed": true}
    AppJS->>Checkbox: Aplica tachado visual (text-decoration: line-through)
    AppJS->>Checkbox: Recalcula barra de progreso general en vivo
```

#### Flujo 3: Autorización OAuth2 y Sincronización con Google Calendar

```mermaid
sequenceDiagram
    autonumber
    actor Usuario as Marcia Guzmán
    participant CalUI as Navegador (/calendar/ o /settings/)
    participant CalBP as app/blueprints/calendar_bp.py
    participant GCalSvc as app/services/google_calendar.py
    participant GoogleAuth as Servidor OAuth2 de Google
    participant DB as MySQL (users table)

    Usuario->>CalUI: Clic en "Conectar Google Calendar"
    CalUI->>CalBP: GET /calendar/connect
    CalBP->>GCalSvc: get_authorization_url()
    GCalSvc->>GCalSvc: Configura Flow con access_type='offline' y prompt='consent'
    GCalSvc-->>CalBP: (auth_url, state)
    CalBP->>CalUI: Redirección 302 a Google Consent Screen
    Usuario->>GoogleAuth: Otorga permisos para Google Calendar v3
    GoogleAuth-->>CalBP: Redirección 302 a /calendar/callback?code=...&state=...
    CalBP->>GCalSvc: exchange_code(code)
    GCalSvc->>GoogleAuth: Intercambio seguro de código por tokens
    GoogleAuth-->>GCalSvc: Retorna Credentials (incluyendo refresh_token offline)
    GCalSvc-->>CalBP: refresh_token extraído
    CalBP->>DB: Actualiza current_user.google_refresh_token
    CalBP->>DB: commit()
    CalBP-->>CalUI: Redirección a /calendar/ con alerta de éxito
```

---

## 6. MODELO DE DATOS Y PERSISTENCIA RELACIONAL

### 6.1 Motor de Base de Datos y Parámetros de Conexión
La solución emplea **MySQL 8.0+** como motor relacional con motor de almacenamiento transaccional **InnoDB**. En entornos de producción sobre plataformas serverless (como **TiDB Cloud Serverless**), el sistema resuelve de forma nativa la negociación de seguridad mediante la función `build_database_uri()` implementada en `app/config.py`:
- Inyección de argumentos de conexión mediante `connect_args`.
- Configuración de contexto TLS/SSL estándar de Python (`ssl.create_default_context()`).
- Establecimiento automático de parámetros de verificación de certificados para mitigar rechazos en redes perimetrales.

### 6.2 Diccionario de Datos y Especificación de Tablas

#### Tabla 1: `users` (Modelo `User`)
Entidad central que almacena los usuarios del sistema.

| Campo | Tipo de Dato SQL | Nulidad | Valor por Defecto | Clave / Restricción | Descripción Técnica |
| :--- | :--- | :---: | :---: | :--- | :--- |
| `id` | `INTEGER` | NO | Auto-increment | Primary Key | Identificador entero único del usuario. |
| `email` | `VARCHAR(120)` | NO | Ninguno | Unique, Index | Correo electrónico de inicio de sesión. |
| `password_hash` | `VARCHAR(255)` | NO | Ninguno | Ninguna | Hash generado mediante `pbkdf2:sha256`. |
| `full_name` | `VARCHAR(120)` | NO | Ninguno | Ninguna | Nombre y apellido oficial del usuario. |
| `avatar_url` | `TEXT` / `LONGTEXT` | SÍ | `NULL` | Ninguna | Imagen de perfil codificada en Data URI Base64 (`data:image/...`). |
| `theme` | `VARCHAR(50)` | NO | `'default'` | Ninguna | Tema activo: `default, ocean, forest, sunset, emprendedora`. |
| `google_refresh_token` | `TEXT` | SÍ | `NULL` | Ninguna | Token OAuth2 offline persistente para Google Calendar. |
| `created_at` | `DATETIME` | NO | `utc_now` | Ninguna | Fecha y hora UTC de creación del registro. |
| `updated_at` | `DATETIME` | NO | `utc_now` | `onupdate=utc_now` | Fecha y hora UTC de última actualización. |

#### Tabla 2: `projects` (Modelo `Project`)
Representa cada uno de los emprendimientos de la socia o proyectos creados en la plataforma.

| Campo | Tipo de Dato SQL | Nulidad | Valor por Defecto | Clave / Restricción | Descripción Técnica |
| :--- | :--- | :---: | :---: | :--- | :--- |
| `id` | `INTEGER` | NO | Auto-increment | Primary Key | Identificador único del proyecto. |
| `name` | `VARCHAR(120)` | NO | Ninguno | Ninguna | Nombre comercial del negocio. |
| `slug` | `VARCHAR(120)` | NO | Ninguno | Unique, Index | Identificador amigable en minúsculas. |
| `color` | `VARCHAR(7)` | NO | `'#6366F1'` | Formato HEX `#RRGGBB` | Color corporativo distintivo para la UI. |
| `icon` | `VARCHAR(50)` | NO | `'bi-briefcase'` | Clase Bootstrap Icon | Nombre de la clase del ícono representativo. |
| `description` | `TEXT` | SÍ | `NULL` | Ninguna | Descripción del rubro comercial. |
| `user_id` | `INTEGER` | SÍ | `NULL` | Foreign Key (`users.id`) | Dueño del proyecto (NULL representa proyectos base). |
| `created_at` | `DATETIME` | NO | `utc_now` | Ninguna | Marca temporal UTC de registro. |
| `updated_at` | `DATETIME` | NO | `utc_now` | `onupdate=utc_now` | Marca temporal UTC de edición. |

#### Tabla 3: `tasks` (Modelo `Task`)
Almacena las actividades, compromisos y tareas asignadas a los proyectos.

| Campo | Tipo de Dato SQL | Nulidad | Valor por Defecto | Clave / Restricción | Descripción Técnica |
| :--- | :--- | :---: | :---: | :--- | :--- |
| `id` | `INTEGER` | NO | Auto-increment | Primary Key | Identificador único de la tarea. |
| `project_id` | `INTEGER` | NO | Ninguno | Foreign Key (`projects.id`) | Emprendimiento al que pertenece la tarea. |
| `user_id` | `INTEGER` | NO | Ninguno | Foreign Key (`users.id`) | Usuario propietario/responsable. |
| `title` | `VARCHAR(200)` | NO | Ninguno | Ninguna | Título descriptivo de la tarea. |
| `description` | `TEXT` | SÍ | `NULL` | Ninguna | Detalle explicativo o notas operativas. |
| `priority` | `VARCHAR(20)` | NO | `'media'` | Dominio restringido | Valores: `'baja'`, `'media'`, `'alta'`, `'urgente'`. |
| `status` | `VARCHAR(20)` | NO | `'pendiente'` | Dominio restringido | Valores: `'pendiente'`, `'en_progreso'`, `'completada'`. |
| `due_date` | `DATETIME` | SÍ | `NULL` | Ninguna | Fecha y hora límite para ejecución. |
| `google_event_id` | `VARCHAR(255)` | SÍ | `NULL` | Ninguna | Identificador del evento en Google Calendar. |
| `sync_pending` | `BOOLEAN` | NO | `0` (`False`) | Ninguna | Indicador de error o pendiente de reintento. |
| `created_at` | `DATETIME` | NO | `utc_now` | Ninguna | Marca temporal de alta. |
| `updated_at` | `DATETIME` | NO | `utc_now` | `onupdate=utc_now` | Marca temporal de última modificación. |

#### Tabla 4: `subtasks` (Modelo `Subtask`)
Desglose secuencial de pasos para una tarea dada (checklist operativo).

| Campo | Tipo de Dato SQL | Nulidad | Valor por Defecto | Clave / Restricción | Descripción Técnica |
| :--- | :--- | :---: | :---: | :--- | :--- |
| `id` | `INTEGER` | NO | Auto-increment | Primary Key | Identificador único de la subtarea. |
| `task_id` | `INTEGER` | NO | Ninguno | Foreign Key (`tasks.id`) | Referencia a la tarea madre asociada. |
| `title` | `VARCHAR(200)` | NO | Ninguno | Ninguna | Descripción del paso a ejecutar. |
| `is_completed` | `BOOLEAN` | NO | `0` (`False`) | Ninguna | Booleano que refleja si el paso fue completado. |
| `sort_order` | `INTEGER` | NO | `0` | Ninguna | Posición de orden relativo (0, 1, 2, ...). |
| `created_at` | `DATETIME` | NO | `utc_now` | Ninguna | Marca temporal de creación. |
| `updated_at` | `DATETIME` | NO | `utc_now` | `onupdate=utc_now` | Marca temporal de cambio de estado. |

#### Tabla 5: `chat_conversations` (Modelo `ChatConversation`)
Sesión o hilo conversacional mantenido con el asistente Pepito IA.

| Campo | Tipo de Dato SQL | Nulidad | Valor por Defecto | Clave / Restricción | Descripción Técnica |
| :--- | :--- | :---: | :---: | :--- | :--- |
| `id` | `INTEGER` | NO | Auto-increment | Primary Key | Identificador único del hilo de chat. |
| `user_id` | `INTEGER` | NO | Ninguno | Foreign Key (`users.id`) | Usuario dueño de la conversación. |
| `title` | `VARCHAR(200)` | NO | `'Nueva conversación'` | Ninguna | Título visible en el menú lateral de chats. |
| `created_at` | `DATETIME` | NO | `utc_now` | Ninguna | Fecha y hora de inicio de la conversación. |
| `updated_at` | `DATETIME` | NO | `utc_now` | `onupdate=utc_now` | Fecha y hora del mensaje más reciente. |

#### Tabla 6: `chat_messages` (Modelo `ChatMessage`)
Mensaje unitario dentro de un hilo conversacional.

| Campo | Tipo de Dato SQL | Nulidad | Valor por Defecto | Clave / Restricción | Descripción Técnica |
| :--- | :--- | :---: | :---: | :--- | :--- |
| `id` | `INTEGER` | NO | Auto-increment | Primary Key | Identificador único del mensaje. |
| `conversation_id` | `INTEGER` | NO | Ninguno | Foreign Key (`chat_conversations.id`) | Referencia al hilo contenedor. |
| `sender` | `VARCHAR(20)` | NO | `'user'` | Dominio restringido | Emisor: `'user'`, `'assistant'`, `'system'`. |
| `content` | `TEXT` | NO | Ninguno | Ninguna | Contenido textual del mensaje. |
| `created_at` | `DATETIME` | NO | `utc_now` | Ninguna | Marca temporal de envío. |

### 6.3 Diagrama Entidad-Relación (Mermaid)

```mermaid
erDiagram
    users ||--o{ projects : "posee (user_id opcional)"
    users ||--o{ tasks : "gestiona (user_id)"
    users ||--o{ chat_conversations : "inicia (user_id)"
    projects ||--o{ tasks : "clasifica (project_id)"
    tasks ||--o{ subtasks : "desglosa en (task_id)"
    chat_conversations ||--o{ chat_messages : "contiene (conversation_id)"

    users {
        int id PK
        string email UK "not null"
        string password_hash "not null"
        string full_name "not null"
        text avatar_url "nullable (Base64)"
        string theme "default 'default'"
        text google_refresh_token "nullable"
        datetime created_at
        datetime updated_at
    }

    projects {
        int id PK
        string name "not null"
        string slug UK "not null"
        string color "format #RRGGBB"
        string icon "Bootstrap icon"
        text description
        int user_id FK "nullable"
        datetime created_at
        datetime updated_at
    }

    tasks {
        int id PK
        int project_id FK "not null"
        int user_id FK "not null"
        string title "not null"
        text description
        string priority "baja|media|alta|urgente"
        string status "pendiente|en_progreso|completada"
        datetime due_date "nullable"
        string google_event_id "nullable"
        boolean sync_pending "default False"
        datetime created_at
        datetime updated_at
    }

    subtasks {
        int id PK
        int task_id FK "not null"
        string title "not null"
        boolean is_completed "default False"
        int sort_order "default 0"
        datetime created_at
        datetime updated_at
    }

    chat_conversations {
        int id PK
        int user_id FK "not null"
        string title "not null"
        datetime created_at
        datetime updated_at
    }

    chat_messages {
        int id PK
        int conversation_id FK "not null"
        string sender "user|assistant|system"
        text content "not null"
        datetime created_at
    }
```

### 6.4 Reglas de Integridad Referencial y Borrado Seguro
- **Borrado en Cascada (`cascade="all, delete-orphan"`):**
  - Si se elimina un usuario, se eliminan sus tareas, listas de chat y mensajes asociados.
  - Si se elimina una tarea (`Task`), se eliminan atómicamente todas sus subtareas hijas (`Subtask`).
  - Si se elimina una conversación (`ChatConversation`), se purgan todos los mensajes contenidos en `ChatMessage`.
- **Regla Fundamental de Negocio: Borrado Seguro de Proyectos:**
  - A nivel del controlador `app/blueprints/projects.py`, antes de emitir cualquier instrucción `DELETE` contra un `Project`, se ejecuta la validación:
    ```python
    if project.tasks.count() > 0:
        flash("No puedes eliminar un emprendimiento que contiene tareas asociadas...", "warning")
        return redirect(url_for("projects.list_projects"))
    ```
  - Esta directriz técnica impide la destrucción accidental del historial operativo de los negocios de la socia comunitaria.

### 6.5 Versionamiento de Esquema con Flask-Migrate y Datos Semilla
- **Alembic:** Todo cambio estructural de base de datos se versiona en el directorio `migrations/versions/`, permitiendo actualizaciones repetibles en producción mediante `flask db upgrade`.
- **Comando Semilla (`flask seed`):** La rutina `app/seed.py` inicializa el entorno de forma idempotente, garantizando la existencia de la cuenta de **Marcia Guzmán** (`marcia@gestorpepito.cl`), la creación de los tres proyectos iniciales (*El Rinconcito de Emiliano*, *Tierra de Bichos*, *Gigantos Juegos*) con sus códigos HEX e íconos correspondientes, y un set de tareas demostrativas con subtareas y fechas de entrega.

---

## 7. DISEÑO DETALLADO DE MÓDULOS Y SERVICIOS DEL DOMINIO

### 7.1 Módulos Controladores (Blueprints)

#### 1. Módulo de Autenticación (`app/blueprints/auth.py`)
- Gestiona el acceso al sistema mediante formularios limpios sin dependencias externas.
- Utiliza `Flask-Login` para iniciar sesión (`login_user`), persistir el estado con cookies firmadas (`session_protection = 'strong'`) y cerrar sesión (`logout_user`).
- El registro (`register`) valida unicidad del correo y fortaleza mínima de la clave antes de almacenarla con hash PBKDF2.

#### 2. Módulo de Panel de Control (`app/blueprints/dashboard.py`)
- Punto de entrada tras el inicio de sesión (`/`).
- Realiza consultas agregadas sobre el modelo `Task` filtradas por `user_id == current_user.id`:
  - `total_pending`: Conteo de tareas con `status == 'pendiente'`.
  - `total_in_progress`: Conteo de tareas con `status == 'en_progreso'`.
  - `total_urgent_today`: Conteo de tareas no completadas cuya fecha límite vence antes del final del día actual o cuya prioridad sea `'urgente'`.
  - `total_completed`: Conteo de tareas con `status == 'completada'`.
- Construye un desglose por emprendimiento activo y una lista ordenada de las 5 tareas prioritarias próximas a vencer.

#### 3. Módulo de Emprendimientos (`app/blueprints/projects.py`)
- Administra el ciclo de vida de los negocios.
- Provee un catálogo curado de 24 íconos Bootstrap (`bi-*`) clasificados semánticamente (comercio y tienda, educación, naturaleza e insectos, juegos de madera y eventos, transporte y gestión).
- Valida la integridad del slug y del código de color HEX.
- Aplica la directriz de borrado seguro descrita en la sección 6.4.

#### 4. Módulo de Tareas y Subtareas (`app/blueprints/tasks.py`)
- Administra la creación, edición, filtrado multivariable (por proyecto, por estado, por texto) y eliminación de tareas.
- Procesa arrays de subtareas provenientes de formularios mediante `request.form.getlist('subtasks[]')`.
- Expone el endpoint `/tasks/subtask/<int:subtask_id>/toggle`:
  - Detecta peticiones AJAX mediante la cabecera `X-Requested-With: XMLHttpRequest`.
  - Alterna el booleano `is_completed` y retorna un payload JSON ligero (`{"status": "success", "is_completed": bool}`).
  - Ofrece degradación elegante: si se invoca desde un formulario tradicional sin JavaScript, redirige a la vista previa mediante `redirect()`.

#### 5. Módulo del Asistente Conversacional (`app/blueprints/chat.py`)
- Controla las conversaciones interactivas con "Pepito IA".
- Al recibir un mensaje, serializa el estado en vivo de la base de datos (nombres de emprendimientos, tareas pendientes por negocio, tareas próximas a vencer) y lo inyecta como directiva de contexto en el System Prompt.
- Invoca a `GroqService.chat()`. Si la respuesta contiene una directiva `task_action`, ejecuta una transacción segura para crear la tarea, enlazarla al emprendimiento adecuado y sincronizarla opcionalmente con Google Calendar.

#### 6. Módulo de Calendario y Agenda (`app/blueprints/calendar_bp.py`)
- Construye la matriz del mes calendario mediante la librería nativa de Python `calendar.monthrange`.
- Asocia cada día del mes a las tareas correspondientes del usuario, renderizando insignias coloreadas con el tono del emprendimiento.
- Incluye botones tipo píldora para filtrar visualmente en cliente las tareas mostradas por negocio.
- Orquesta las rutas de conexión OAuth2 (`/calendar/connect`), recepción de credenciales (`/calendar/callback`), desconexión (`/calendar/disconnect`) y reintento de sincronización manual (`/calendar/sync/<task_id>`).

#### 7. Módulo de Ajustes y Personalización (`app/blueprints/settings.py`)
- Permite actualizar el nombre completo del usuario y seleccionar el tema cromático (`theme`).
- Procesa la subida de avatares mediante el endpoint `/settings/avatar`:
  - Valida extensiones permitidas (`png`, `jpg`, `jpeg`, `webp`).
  - Restringe el tamaño máximo a 2 MB.
  - Convierte el flujo de bytes a Data URI Base64 (`data:image/<ext>;base64,<data>`), almacenándolo directamente en la columna `User.avatar_url`. Esto evita dependencias de carpetas de subida temporales en entornos de hosting efímeros (como contenedores Render gratuitos).

---

### 7.2 Servicio de Asistencia Inteligente con Groq (`app/services/groq_service.py`)

El servicio de IA centraliza las llamadas hacia la infraestructura de **Groq Cloud**. Se implementó con las siguientes consideraciones de resiliencia y estructuración:

1. **Gestión de Modelos con Fallbacks Declarativos:**
   - Modelo primario: `openai/gpt-oss-20b` (optimizado para inferencia en milisegundos).
   - Modelos de contingencia: `openai/gpt-oss-120b` y `qwen/qwen3.8-27b`.
   - Si la API reporta saturación, degradación de cuota (HTTP 429) o indisponibilidad en el modelo primario, el servicio itera automáticamente sobre la lista de modelos de respaldo sin interrumpir la experiencia de la usuaria.

2. **Inyección Dinámica de Contexto:**
   El System Prompt se elabora en tiempo de ejecución combinando el perfil empático de "Pepito" (asistente de productividad cálido, claro y adaptado a la socia Marcia) con un volcado JSON del estado del sistema:
   ```text
   Contexto vivo del usuario:
   - Emprendimientos: El Rinconcito de Emiliano (#F59E0B), Tierra de Bichos (#10B981), Gigantos Juegos (#6366F1).
   - Tareas urgentes hoy: [Lista de tareas con fecha de hoy]
   - Resumen de pendientes: El Rinconcito (3), Tierra de Bichos (1), Gigantos (4).
   ```

3. **Protocolo de Acciones Estructuradas (`task_action`):**
   Cuando el usuario solicita explícitamente programar una actividad (ej. *"Recuérdame actualizar el catálogo de juegos gigantes de madera el viernes a las 15:00 en Gigantos Juegos"*), el modelo genera el texto de respuesta y agrega al final un bloque delimitado:
   ````text
   ```task_action
   {
     "project_slug": "gigantos-juegos",
     "title": "Actualizar catálogo de juegos de madera para colegios",
     "priority": "alta",
     "due_date": "2026-11-28 15:00:00",
     "subtasks": ["Fotografiar juegos nuevos", "Fijar tarifas de arriendo", "Exportar PDF para enviar a colegios"]
   }
   ```
   ````
   El servicio cuenta con un analizador sintáctico mediante expresiones regulares que extrae, valida y deserializa el bloque JSON, retornando una tupla `(mensaje_limpio, diccionario_accion)` lista para su persistencia transaccional.

---

### 7.3 Servicio de Integración con Google Calendar (`app/services/google_calendar.py`)

La integración con Google Calendar v3 se basa en el flujo estándar de aplicación web de Google Identity:

1. **Alcance y Credenciales:**
   - Alcance solicitado: `https://www.googleapis.com/auth/calendar.events` (lectura y escritura de eventos en la agenda principal).
   - `Flow.from_client_config()` parametrizado con `client_id` y `client_secret`.
   - Parámetros forzados: `access_type='offline'` y `prompt='consent'`, asegurando que Google emita un `refresh_token` duradero en la primera autorización.

2. **Manejo Idempotente de Eventos:**
   - `create_task_event(user, task)`: Construye un recurso `Event` con título, descripción y fecha/hora formateada en RFC 3339. Invoca `events().insert()`. Almacena el `event['id']` en `Task.google_event_id`.
   - `update_task_event(user, task)`: Si la tarea ya posee un `google_event_id`, invoca `events().update()`, manteniendo sincronizadas las modificaciones de título, hora o estado.
   - `delete_task_event(user, task)`: Al eliminar una tarea en la web, remueve el evento en Google Calendar vía `events().delete()`.
   - En caso de desconexión de red o token revocado, captura excepciones (`HttpError`), marca `task.sync_pending = True` y registra el error de forma segura en los logs.

---

### 7.4 Servicio Alternativo de IA Gemini (`app/services/gemini_service.py`)
Módulo mantenido para compatibilidad hacia atrás basado en `google-generativeai==0.8.3`. Puede activarse alternativamente si se configura `GEMINI_API_KEY` en el entorno, proveyendo un esquema idéntico de respuesta y extracción de acciones estructuradas.

---

## 8. CATÁLOGO DE ENDPOINTS Y ESPECIFICACIÓN DE RUTAS HTTP

La siguiente tabla describe de manera exhaustiva todos los endpoints HTTP provistos por el sistema:

| Método | Ruta URL | Blueprint | Función Controladora | Autenticación | Descripción y Respuestas |
| :--- | :--- | :--- | :--- | :---: | :--- |
| `GET` | `/` | `dashboard` | `index` | Requerida | Renderiza el panel de control con métricas en vivo. |
| `GET` | `/auth/login` | `auth` | `login` | Pública | Muestra el formulario de inicio de sesión. |
| `POST` | `/auth/login` | `auth` | `login` | Pública | Valida credenciales e inicia sesión con Flask-Login. |
| `GET` | `/auth/register` | `auth` | `register` | Pública | Muestra el formulario de creación de cuenta. |
| `POST` | `/auth/register` | `auth` | `register` | Pública | Procesa alta de nuevo usuario con contraseña en hash. |
| `GET` | `/auth/logout` | `auth` | `logout` | Requerida | Invalida la sesión actual y redirige a `/auth/login`. |
| `GET` | `/projects/` | `projects` | `list_projects` | Requerida | Lista todos los emprendimientos del usuario con métricas. |
| `GET` | `/projects/create` | `projects` | `create_project` | Requerida | Formulario para dar de alta un nuevo emprendimiento. |
| `POST` | `/projects/create` | `projects` | `create_project` | Requerida | Persiste un nuevo emprendimiento (color HEX, ícono, slug). |
| `GET` | `/projects/<id>/edit`| `projects` | `edit_project` | Requerida | Formulario de edición de información del emprendimiento. |
| `POST`| `/projects/<id>/edit`| `projects` | `edit_project` | Requerida | Actualiza nombre, color, ícono o descripción del proyecto. |
| `POST`| `/projects/<id>/delete`| `projects` | `delete_project`| Requerida | Ejecuta la regla de borrado seguro (rechaza si tiene tareas). |
| `GET` | `/tasks/` | `tasks` | `list_tasks` | Requerida | Listado general de tareas con filtros (proyecto, estado, texto).|
| `GET` | `/tasks/create` | `tasks` | `create_task` | Requerida | Formulario de creación de tarea con checklist de subtareas. |
| `POST` | `/tasks/create` | `tasks` | `create_task` | Requerida | Persiste tarea y subtareas; sincroniza con Google Calendar.|
| `GET` | `/tasks/<id>/edit` | `tasks` | `edit_task` | Requerida | Formulario de edición completa de tarea y sus subtareas. |
| `POST` | `/tasks/<id>/edit` | `tasks` | `edit_task` | Requerida | Actualiza datos y orden de subtareas; actualiza Calendar. |
| `POST` | `/tasks/<id>/status`| `tasks` | `change_status` | Requerida | Cambio rápido de estado (`pendiente`, `en_progreso`, etc.). |
| `POST` | `/tasks/<id>/delete`| `tasks` | `delete_task` | Requerida | Elimina la tarea, sus subtareas y el evento de Calendar. |
| `POST` | `/tasks/subtask/<id>/toggle`| `tasks` | `toggle_subtask`| Requerida | Endpoint AJAX para alternar el checkbox de una subtarea. |
| `GET` | `/chat/` | `chat` | `index` | Requerida | Carga la conversación de chat activa y su historial. |
| `POST` | `/chat/` | `chat` | `send_message` | Requerida | Procesa mensaje del usuario, consulta a Groq y crea tareas. |
| `GET` | `/chat/conversation/<id>`| `chat`| `load_conversation`| Requerida| Cambia la conversación activa en pantalla. |
| `POST` | `/chat/new` | `chat` | `new_conversation`| Requerida | Crea un nuevo hilo de conversación limpio. |
| `GET` | `/calendar/` | `calendar_bp`| `index` | Requerida | Renderiza la cuadrícula del calendario mensual actual. |
| `GET` | `/calendar/connect` | `calendar_bp`| `connect_google`| Requerida | Genera URL de consentimiento OAuth2 e inicia el flujo. |
| `GET` | `/calendar/callback`| `calendar_bp`| `google_callback`| Requerida | Procesa el `code` de Google y almacena `refresh_token`. |
| `POST` | `/calendar/disconnect`| `calendar_bp`| `disconnect` | Requerida | Revoca token localmente y limpia credenciales en BD. |
| `POST` | `/calendar/sync/<id>`| `calendar_bp`| `manual_sync` | Requerida | Reintenta sincronización de una tarea hacia Google Calendar. |
| `GET` | `/settings/` | `settings` | `index` | Requerida | Panel de configuración de usuario, tema y Google Calendar. |
| `POST` | `/settings/profile` | `settings` | `update_profile`| Requerida | Actualiza nombre completo y tema cromático del usuario. |
| `POST` | `/settings/avatar` | `settings` | `upload_avatar` | Requerida | Carga imagen local, la convierte a Base64 y la guarda en BD. |

---

## 9. SEGURIDAD, CRIPTOGRAFÍA Y CONTROL DE ACCESO

### 9.1 Mecanismos de Autenticación y Gestión de Sesiones
- **Almacenamiento de Contraseñas:** Se utiliza `werkzeug.security.generate_password_hash` empleando el algoritmo `pbkdf2:sha256` con salt aleatorio de 16 bytes y miles de iteraciones de derivación de claves. Bajo ningún concepto se persisten claves en texto plano.
- **Protección de Sesiones:** La cookie de sesión emitida por Flask-Login cuenta con la directiva `session_protection = "strong"`. Esto asegura que cualquier variación sospechosa en la cabecera `User-Agent` o en la dirección IP del cliente invalide automáticamente la sesión activa, previniendo ataques de fijación de sesión (*Session Fixation*).
- **Protección de Rutas:** Todas las rutas privadas se encuentran aseguradas con el decorador `@login_required`. Intentos no autenticados son redirigidos de inmediato a `/auth/login` preservando el parámetro `next` de retorno seguro.

### 9.2 Aislamiento de Datos por Tenant (`user_id`)
El sistema implementa un control de acceso estricto en la capa de controladores:
- Toda consulta para listar o modificar tareas, proyectos o conversaciones incluye como predicado obligatorio `Model.user_id == current_user.id`.
- Si un usuario autenticado intenta manipular un identificador de tarea o proyecto que no le pertenece mediante manipulación de URLs (`IDOR - Insecure Direct Object Reference`), la aplicación aborta con error `404 Not Found` o redirige informando acceso no autorizado.

### 9.3 Mitigación de Vulnerabilidades Web (OWASP Top 10)
1. **Inyección SQL (SQLi):** Se mitiga mediante el uso universal de **SQLAlchemy ORM**. Todas las consultas son parametrizadas en la capa del dialecto de PyMySQL, impidiendo la concatenación de cadenas en sentencias SQL.
2. **Cross-Site Scripting (XSS):** El motor Jinja2 tiene activado el escape automático (*autoescaping*) de etiquetas HTML por defecto. Los contenidos ingresados por el usuario se renderizan neutralizando caracteres especiales (`<`, `>`, `&`, `"`).
3. **Subida Insegura de Archivos (Unrestricted File Upload):** El endpoint de avatar no guarda archivos en el sistema de archivos del servidor (lo que podría habilitar la ejecución de scripts maliciosos `.php` o `.py`). La imagen se valida por extensión (`png, jpg, jpeg, webp`), se comprueba su tamaño (< 2 MB) y se codifica como un string Base64 inerte en la columna `User.avatar_url`.

### 9.4 Tratamiento Seguro de Secretos y Sanitización de Logs
- Todos los secretos sensibles (`SECRET_KEY`, credenciales de base de datos, `GROQ_API_KEY`, `GOOGLE_CLIENT_SECRET`) se configuran exclusivamente a través de variables de entorno mediante `python-dotenv` y jamás se versionan en Git.
- En la función `build_database_uri()`, las contraseñas de conexión son codificadas para evitar errores con caracteres especiales (`quote_plus`).
- Los logs del servidor omiten intencionalmente la impresión de tokens de autorización OAuth2, refresh tokens o contraseñas.

---

## 10. DISEÑO DE INTERFAZ DE USUARIO Y ACCESIBILIDAD

### 10.1 Estrategia Mobile-First y Adaptabilidad Offcanvas
Dado que la socia comunitaria atiende sus emprendimientos desde su teléfono móvil mientras realiza entregas o supervisa la cocina, el diseño visual priorizó pantallas táctiles pequeñas:
- **Barra de Navegación Móvil (Top Navbar):** Muestra el logotipo de la aplicación y un botón tipo hamburguesa que despliega el menú lateral sin superponerse destructivamente con el contenido.
- **Componente Offcanvas de Bootstrap 5:** El menú lateral de navegación se oculta suavemente hacia la izquierda en pantallas menores a 992 px (`d-lg-none`), manteniendo accesible toda la botonera funcional.
- **Tarjetas y Botoneras Adaptativas:** Los botones de acción cuentan con áreas de toque (*touch targets*) de al menos 44 px de alto, facilitando su pulsación táctil con una sola mano.

### 10.2 Sistema de 5 Temas Cromáticos Dinámicos
La aplicación implementa una arquitectura CSS modular controlada por el atributo `data-theme` en la raíz `<html>`. Las variables CSS maestras (`--sidebar-bg`, `--primary-accent`, `--bg-body`, `--card-bg`, etc.) se redefinen dinámicamente según la preferencia del usuario:

| Tema | Identificador | Tono Principal | Propósito y Sensación de Diseño |
| :--- | :--- | :--- | :--- |
| **Corporativo (Default)** | `'default'` | Azul Profundo (`#2563EB`) | Aspecto profesional, sobrio y de alto contraste. |
| **Océano** | `'ocean'` | Cyan / Petróleo (`#0284C7`) | Frescura, tranquilidad y orden visual. |
| **Bosque** | `'forest'` | Verde Esmeralda (`#059669`) | Conexión con la naturaleza y divulgación ambiental (ideal para *Tierra de Bichos*). |
| **Atardecer** | `'sunset'` | Ámbar / Naranja (`#D97706`) | Calidez comercial y cercanía (inspirado en la tienda *El Rinconcito de Emiliano*). |
| **Emprendedora** | `'emprendedora'`| Magenta / Púrpura (`#7C3AED`) | Identidad vibrante y dinamismo lúdico (vinculado a *Gigantos Juegos*). |

El cambio de tema se previsualiza instantáneamente en el cliente gracias a un escuchador de eventos en JavaScript y se persiste de manera permanente en la base de datos al enviar el formulario.

### 10.3 Catálogo de Íconos y Mapeo de Compatibilidad
El sistema provee una cuadrícula interactiva con **24 íconos Bootstrap** seleccionables al registrar o editar un emprendimiento. Cada ícono cuenta con un mapeo de compatibilidad retroactiva (`ICON_MAP`) definido en `app/__init__.py` y en la plantilla base, asegurando que nombres de íconos antiguos (como los procedentes de la librería Lucide: `UtensilsCrossed`, `Sprout`, `PartyPopper`) se traduzcan automáticamente a sus correspondientes clases vectoriales `bi-*` sin romper la interfaz gráfica.

---

## 11. ENTORNO DE DESPLIEGUE, INFRAESTRUCTURA Y OPERACIONES

### 11.1 Configuración de Variables de Entorno (`.env`)
El archivo `.env` gobierna el comportamiento de la plataforma sin requerir modificaciones en el código fuente. A continuación se presenta la plantilla estándar de producción:

```ini
# Configuración del Núcleo Flask
FLASK_ENV=production
FLASK_DEBUG=0
SECRET_KEY=c3f7b9e8a1d2c4e5f60718293a4b5c6d7e8f90123456789abcdef0123456789a

# Base de Datos Relacional (MySQL / TiDB Cloud Serverless)
DATABASE_URL=mysql+pymysql://2Hxxx.root:PasswordSegura123@gateway01.us-east-1.prod.aws.tidbcloud.com:4000/gestor_pepito?ssl_verify_cert=true

# Asistente Inteligente Pepito IA (Groq Cloud API)
GROQ_API_KEY=gsk_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx

# Integración con Google Calendar API v3
GOOGLE_CLIENT_ID=xxxxxxxxxxxx-xxxxxxxxxxxxxxxxxxxxxxxx.apps.googleusercontent.com
GOOGLE_CLIENT_SECRET=GOCSPX-xxxxxxxxxxxxxxxxxxxxxxxx
GOOGLE_REDIRECT_URI=https://gestor-pepito.onrender.com/calendar/callback

# Puerto de Escucha (Opcional, Gunicorn usa $PORT)
PORT=5000
```

### 11.2 Procedimiento de Instalación y Despliegue en Servidor

Para realizar el despliegue del sistema en un servidor Linux (Ubuntu/Debian) o en un entorno de pruebas local, se debe seguir la siguiente secuencia de comandos:

```bash
# 1. Clonar el repositorio de código fuente
git clone <URL_DEL_REPOSITORIO>/gestor-pepito-flask.git
cd gestor-pepito-flask

# 2. Crear y activar el entorno virtual de Python
python3 -m venv venv
source venv/bin/activate

# 3. Actualizar el gestor de paquetes pip e instalar dependencias
pip install --upgrade pip
pip install -r requirements.txt

# 4. Configurar el archivo de variables de entorno
cp .env.example .env
nano .env  # Editar con las credenciales reales de MySQL, Groq y Google

# 5. Ejecutar migraciones de esquema de base de datos
flask db upgrade

# 6. (Opcional) Cargar datos iniciales de demostración
flask seed

# 7. Ejecución con servidor WSGI para producción (Gunicorn)
gunicorn --bind 0.0.0.0:5000 wsgi:app --workers 2 --threads 4 --timeout 120
```

### 11.3 Topología Cloud en Producción (Render + TiDB Serverless)
En el entorno productivo de referencia:
- **Capa Web (PaaS Render):** El repositorio se compila automáticamente mediante el *Build Command* `pip install -r requirements.txt && flask db upgrade` y se ejecuta mediante el comando de inicio `gunicorn wsgi:app`.
- **Capa de Persistencia (TiDB Cloud Serverless):** Base de datos relacional distribuida y elástica compatible con el dialecto MySQL. Proporciona certificados SSL validados mediante TLS 1.3 sin costo de mantenimiento de hardware.
- **Capa de IA (Groq Cloud):** Peticiones HTTPS salientes hacia los servidores LPU de Groq en Dallas/Silicon Valley con tiempos de respuesta de milisegundos.

---

## 12. ASEGURAMIENTO DE CALIDAD Y VALIDACIÓN DE FLUJOS

### 12.1 Matriz de Casos de Prueba Verificados
Durante las fases de integración y pruebas de aceptación de usuario (UAT), se validaron los siguientes escenarios operativos críticos:

| ID | Escenario de Prueba | Entrada / Acción | Resultado Esperado | Resultado Obtenido | Estado |
| :---: | :--- | :--- | :--- | :--- | :---: |
| **CP-01** | Inicio de sesión con credenciales correctas | Email `marcia@gestorpepito.cl` y clave configurada | Acceso concedido; redirección al Dashboard con bienvenida | Acceso correcto; sesión establecida en cookie cifrada | **APROBADO** |
| **CP-02** | Inicio de sesión con clave incorrecta | Clave aleatoria errónea | Acceso denegado; mensaje flash de error en rojo | Mensaje visible: "Credenciales inválidas" | **APROBADO** |
| **CP-03** | Regla de Borrado Seguro de Proyecto | Clic en eliminar emprendimiento con tareas pendientes | Bloqueo de la operación; advertencia informativa en pantalla | Operación rechazada; proyecto y tareas intactos en BD | **APROBADO** |
| **CP-04** | Creación de Tarea con Subtareas | Formulario con 3 ítems en checklist dinámico | Tarea persistida y 3 registros creados en tabla `subtasks` | Correctamente persistidos con `sort_order` ordenado | **APROBADO** |
| **CP-05** | Alternancia de Subtarea vía AJAX | Clic en checkbox de subtarea en navegador | Cambio en BD de `is_completed`, texto tachado sin recarga | Petición `fetch` exitosa con status 200 y DOM actualizado | **APROBADO** |
| **CP-06** | Creación conversacional de Tarea (Pepito IA)| Instrucción natural: "Crea tarea urgente actualizar catálogo de juegos gigantes para colegio" | Pepito IA responde y genera bloque `task_action` en BD | Tarea insertada en BD vinculada al proyecto Gigantos Juegos | **APROBADO** |
| **CP-07** | Sincronización Google Calendar | Tarea con fecha límite y usuario con Calendar conectado | Creación de evento en Google Calendar y guardado de `id` | Evento visible en app móvil de Google Calendar | **APROBADO** |
| **CP-08** | Navegación Móvil Offcanvas | Clic en icono hamburguesa en pantalla de 375 px de ancho | Despliegue fluido del menú lateral sin desbordamiento | Offcanvas se despliega y permite navegar entre módulos | **APROBADO** |
| **CP-09** | Cambio de Tema Visual | Selección de tema "Bosque" en Ajustes | Interfaz adopta paleta verde y persiste al recargar | Atributo `data-theme="forest"` activo y guardado en BD | **APROBADO** |
| **CP-10** | Carga de Avatar en Base64 | Subida de imagen PNG de 1.2 MB | Imagen se convierte a Data URI y se muestra en navbar | Imagen persistida en `avatar_url` y renderizada con éxito | **APROBADO** |

### 12.2 Registro de Bugs Resueltos Durante el Ciclo de Vida
1. **Conflicto de contexto de apilamiento en modales Bootstrap (*Stacking Context*):**
   - *Problema:* Los modales de Bootstrap se renderizaban detrás del fondo oscuro (*backdrop*) debido a estilos con transformaciones CSS en contenedores padres.
   - *Solución:* Se incorporó un controlador en `app.js` que traslada automáticamente los modales al nodo raíz `document.body` al inicializarse la página.
2. **Rechazo de conexión SSL en TiDB Cloud Serverless:**
   - *Problema:* El conector PyMySQL rechazaba el handshake SSL en entornos de despliegue cloud si faltaba el contexto SSL adecuado.
   - *Solución:* Se programó la función auxiliar `build_database_uri()` en `config.py`, instanciando `ssl.create_default_context()` de manera nativa en los argumentos de conexión.
3. **Mapeo de íconos antiguos procedentes de librerías anteriores:**
   - *Problema:* Nombres de íconos como `UtensilsCrossed` no se visualizaban en Bootstrap Icons.
   - *Solución:* Creación del filtro Jinja `project_icon` con tabla de mapeo de equivalencias hacia `bi-*`.

---

## 13. ESTADO DE MADUREZ, DEUDA TÉCNICA Y TRABAJO FUTURO

### 13.1 Nivel de Madurez Actual
El software **Gestor Pepito** ha alcanzado el estado de **Versión 1.0.0 Estable (Producción)**. Se encuentra plenamente desplegado, probado funcionalmente y listo para la explotación operativa de la socia comunitaria.

### 13.2 Deuda Técnica Identificada
- **Cola de Tareas Asíncronas en Segundo Plano:**
  - *Situación actual:* Las llamadas a la API de Google Calendar y a Groq Cloud se ejecutan sincrónicamente dentro del ciclo de vida de la petición HTTP.
  - *Impacto:* Si la API de Google presenta latencias temporales, la usuaria percibe una demora adicional de 1 a 2 segundos en el envío del formulario.
  - *Mitigación futura:* Implementación de un gestor de colas de mensajes ligero (como Celery o RQ respaldado por Redis) para desacoplar las llamadas a servicios externos en tareas en segundo plano (*background workers*).
- **Cobertura de Pruebas Unitarias Automatizadas:**
  - *Situación actual:* La validación del sistema se ha ejecutado mediante pruebas manuales sistemáticas, scripts de verificación y UAT.
  - *Mitigación futura:* Incorporación de una suite de pruebas automatizadas con `pytest` y `pytest-flask` con ejecución integrada en un pipeline de CI/CD (GitHub Actions).

### 13.3 Líneas de Trabajo Futuro (Roadmap)
1. **Notificaciones Push y Recordatorios vía WhatsApp:** Integración de la API de WhatsApp Business o notificaciones push del navegador (Service Workers) para avisar con 2 horas de anticipación cuando una tarea urgente esté próxima a expirar.
2. **Generación de Reportes Ejecutivos (PDF/Excel):** Módulo de exportación mensual de actividades completadas por negocio, facilitando a la socia el cálculo de pedidos entregados y horas invertidas.
3. **Soporte Multiusuario Ampliado:** Capacidad de incorporar colaboradores o ayudantes temporales con permisos restringidos de solo lectura o solo marcado de subtareas en pedidos específicos.
4. **Módulo de Gestión y Reportería Diferenciada por Figura Jurídica:** Implementación de filtros y vistas analíticas para segregar formalmente la trazabilidad operativa, rendición de gastos y flujos de facturación entre **Persona Natural** (*El Rinconcito de Emiliano*) y la sociedad **Emijuedu SpA** (*Tierra de Bichos* y *Gigantos Juegos*).

---

## 14. CONCLUSIONES Y RECOMENDACIONES DE INGENIERÍA

### 14.1 Conclusiones
1. **Cumplimiento Integral de Objetivos:** El proyecto **Gestor Pepito** resolvió satisfactoriamente los desafíos operativos de dispersión y sobrecarga cognitiva diagnosticados en la socia comunitaria Marcia Guzmán, unificando la administración de sus tres microemprendimientos en un entorno accesible, moderno y seguro.
2. **Idoneidad de la Arquitectura Seleccionada:** La decisión de ingeniería de emplear una arquitectura monolítica modular en Python/Flask con Jinja2 y Bootstrap 5 demostró ser altamente eficiente. Evitó la complejidad innecesaria y el peso de bundles que introducen frameworks como React o Next.js, logrando tiempos de carga óptimos en dispositivos móviles conectados a redes 4G estándar.
3. **Innovación Práctica con Inteligencia Artificial:** La integración del asistente conversacional "Pepito IA" con inferencia ultrarrápida a través de Groq Cloud representó un avance sustancial sobre los sistemas tradicionales de gestión de tareas. La capacidad de interpretar órdenes en lenguaje natural y crear registros estructurados en la base de datos elimina barreras tecnológicas de entrada para usuarios no especializados.
4. **Sostenibilidad y Mantenimiento:** La estructura del código, regida por el patrón Application Factory, capas de servicios aisladas y migraciones declarativas con Alembic, garantiza que el software pueda ser mantenido y evolucionado con bajo esfuerzo por futuras cohortes de estudiantes o equipos de desarrollo.

### 14.2 Recomendaciones de Ingeniería
- **Monitoreo de Cuotas de API:** Se recomienda vigilar periódicamente el consumo de tokens en la plataforma Groq Cloud y la vigencia de las credenciales OAuth2 de Google para evitar interrupciones de servicio.
- **Respaldos de Base de Datos:** Establecer rutinas programadas de respaldos lógicos (`mysqldump` o snapshots automáticos en TiDB Cloud) para salvaguardar la información ante contingencias.
- **Capacitación Continua:** Mantener a disposición de la socia el documento complementario `MANUAL_DE_USUARIO.md`, diseñado con lenguaje cercano y sin tecnicismos para facilitar la adopción completa de todas las funcionalidades.

---

*Fin del Informe Técnico.*  
**Gestor Pepito — Proyecto Integrador A+S | CFT Maule — 2026**
