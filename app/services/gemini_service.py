"""
Servicio de integración con Google Gemini API para el Asistente "Pepito IA".
Gestiona la construcción de contexto real del usuario (emprendimientos y tareas),
la generación de respuestas conversacionales en español y la ejecución segura
de acciones sobre tareas (creación en base de datos validando proyecto y usuario).
"""
from datetime import datetime
import json
import logging
import os
import re
import unicodedata
from typing import Any, Dict, List, Optional, Tuple
from flask import current_app, has_app_context
import google.generativeai as genai
from app.extensions import db
from app.models import ChatConversation, Project, Task, User
from app.blueprints.projects import get_accessible_projects
from app.blueprints.tasks import parse_due_date

logger = logging.getLogger(__name__)

# Valores de API Key que se consideran marcadores de posición no configurados
PLACEHOLDER_API_KEYS = {
    "",
    "tu_api_key_de_gemini_aqui",
    "tu_api_key_aqui",
    "your_api_key",
    "your_gemini_api_key",
    "none",
    "null",
}

# Límite por defecto de tareas enviadas en el contexto para cuidar el uso de tokens
DEFAULT_MAX_CONTEXT_TASKS = 25
DEFAULT_MAX_HISTORY_MESSAGES = 10

# Expresiones regulares para detectar bloques JSON de acciones emitidos por el modelo
TASK_ACTION_BLOCK_RE = re.compile(
    r"```(?:task_action|json)\s*([\s\S]*?)```", re.IGNORECASE
)

# Orden de prioridad para priorizar tareas activas en el contexto
PRIORITY_SORT_WEIGHT = {
    "urgente": 0,
    "alta": 1,
    "media": 2,
    "baja": 3,
}


def _normalize_text(value: str) -> str:
    """Normaliza una cadena a minúsculas y sin tildes para comparaciones flexibles."""
    normalized = unicodedata.normalize("NFKD", value or "")
    ascii_text = normalized.encode("ascii", "ignore").decode("ascii")
    return re.sub(r"\s+", " ", ascii_text.lower()).strip()


def _sanitize_error_message(raw_error: str, api_key: Optional[str] = None) -> str:
    """Oculta cualquier aparición accidental de la API key en mensajes de log."""
    sanitized = str(raw_error or "Error desconocido")
    if api_key and len(api_key) > 4:
        sanitized = sanitized.replace(api_key, "***REDACTED_KEY***")
    # Ocultar posibles cadenas con formato de Google API Key (AIza...)
    sanitized = re.sub(r"AIza[0-9A-Za-z\-_]{20,}", "***REDACTED_KEY***", sanitized)
    return sanitized


def build_user_context(
    user: User,
    active_conversation: Optional[ChatConversation] = None,
    max_tasks: int = DEFAULT_MAX_CONTEXT_TASKS,
    max_history: int = DEFAULT_MAX_HISTORY_MESSAGES,
) -> Dict[str, Any]:
    """
    Construye el diccionario de contexto con datos reales del usuario autenticado:
    - Lista de emprendimientos accesibles (id, nombre, slug, descripción).
    - Tareas activas y recientes limitadas a `max_tasks` para no exceder tokens.
    - Métricas resumen de tareas por estado y urgencia.
    - Historial reciente de la conversación activa.
    """
    if not user or not getattr(user, "id", None):
        return {
            "user_id": None,
            "user_name": "Usuaria",
            "current_date": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "projects": [],
            "tasks": [],
            "metrics": {
                "pendientes": 0,
                "en_progreso": 0,
                "completadas": 0,
                "urgentes": 0,
            },
            "history": [],
        }

    projects = get_accessible_projects(user.id)
    projects_data: List[Dict[str, Any]] = [
        {
            "id": proj.id,
            "name": proj.name,
            "slug": proj.slug,
            "description": (proj.description or "").strip(),
        }
        for proj in projects
    ]
    projects_by_id: Dict[int, str] = {proj.id: proj.name for proj in projects}

    # Consultar conteos reales para el resumen general
    user_tasks_query = Task.query.filter_by(user_id=user.id)
    pending_count = user_tasks_query.filter(Task.status == "pendiente").count()
    in_progress_count = user_tasks_query.filter(Task.status == "en_progreso").count()
    completed_count = user_tasks_query.filter(Task.status == "completada").count()
    urgent_count = user_tasks_query.filter(
        Task.status != "completada", Task.priority == "urgente"
    ).count()

    # Obtener tareas activas (pendientes y en_progreso) y algunas recientes
    active_tasks = (
        Task.query.filter(
            Task.user_id == user.id,
            Task.status != "completada",
        )
        .order_by(
            Task.due_date.is_(None),
            Task.due_date.asc(),
            Task.created_at.desc(),
        )
        .limit(max_tasks)
        .all()
    )

    # Ordenar en memoria dando prioridad a urgentes/altas y fechas próximas
    active_tasks.sort(
        key=lambda t: (
            PRIORITY_SORT_WEIGHT.get(t.priority, 9),
            t.due_date is None,
            t.due_date or datetime.max,
        )
    )

    selected_tasks = active_tasks[:max_tasks]
    # Si hay espacio en el límite, incluir las últimas tareas completadas como referencia
    remaining_slots = max(0, min(5, max_tasks - len(selected_tasks)))
    if remaining_slots > 0:
        recent_completed = (
            Task.query.filter_by(user_id=user.id, status="completada")
            .order_by(Task.updated_at.desc(), Task.id.desc())
            .limit(remaining_slots)
            .all()
        )
        selected_tasks.extend(recent_completed)

    tasks_data: List[Dict[str, Any]] = []
    for task in selected_tasks:
        due_str: Optional[str] = None
        if task.due_date:
            if task.due_date.hour or task.due_date.minute:
                due_str = task.due_date.strftime("%Y-%m-%d %H:%M")
            else:
                due_str = task.due_date.strftime("%Y-%m-%d")

        sub_total = task.subtasks_total
        sub_done = task.subtasks_completed

        tasks_data.append(
            {
                "id": task.id,
                "title": task.title,
                "project_id": task.project_id,
                "project_name": projects_by_id.get(
                    task.project_id,
                    task.project.name if task.project else "Sin emprendimiento",
                ),
                "priority": task.priority,
                "status": task.status,
                "due_date": due_str,
                "subtasks": f"{sub_done}/{sub_total}" if sub_total > 0 else None,
            }
        )

    history_data: List[Dict[str, str]] = []
    if active_conversation is not None:
        all_msgs = active_conversation.messages.all()
        recent_msgs = all_msgs[-max_history:] if len(all_msgs) > max_history else all_msgs
        for msg in recent_msgs:
            history_data.append(
                {
                    "sender": msg.sender,
                    "content": msg.content,
                }
            )

    return {
        "user_id": user.id,
        "user_name": user.full_name,
        "current_date": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "projects": projects_data,
        "tasks": tasks_data,
        "metrics": {
            "pendientes": pending_count,
            "en_progreso": in_progress_count,
            "completadas": completed_count,
            "urgentes": urgent_count,
        },
        "history": history_data,
    }


class GeminiService:
    """
    Cliente de integración con Google Gemini para el asistente "Pepito IA".
    Permite responder consultas sobre los emprendimientos de la usuaria y
    ejecutar la creación real de tareas en la base de datos.
    """

    def __init__(
        self,
        api_key: Optional[str] = None,
        model_name: Optional[str] = None,
    ):
        if api_key is None:
            if has_app_context():
                api_key = current_app.config.get("GEMINI_API_KEY", "")
            else:
                api_key = os.environ.get("GEMINI_API_KEY", "")

        if model_name is None:
            if has_app_context():
                model_name = current_app.config.get("GEMINI_MODEL", "gemini-1.5-flash")
            else:
                model_name = os.environ.get("GEMINI_MODEL", "gemini-1.5-flash")

        self.api_key: str = (api_key or "").strip()
        self.model_name: str = (model_name or "gemini-1.5-flash").strip()
        self.last_error: Optional[str] = None
        self.last_created_tasks: List[Dict[str, Any]] = []

    @property
    def is_configured(self) -> bool:
        """Indica si existe una clave GEMINI_API_KEY válida configurada en el entorno."""
        if not self.api_key:
            return False
        return self.api_key.lower() not in PLACEHOLDER_API_KEYS

    def build_system_instruction(self, context: Optional[Dict[str, Any]] = None) -> str:
        """
        Construye las instrucciones del sistema en español para orientar a Pepito IA
        al dominio de los emprendimientos de la usuaria y definir el protocolo de acciones.
        """
        ctx = context or {}
        user_name = ctx.get("user_name") or "Emprendedora"
        current_date = ctx.get("current_date") or datetime.now().strftime("%Y-%m-%d %H:%M")
        projects = ctx.get("projects") or []
        tasks = ctx.get("tasks") or []
        metrics = ctx.get("metrics") or {}

        if projects:
            projects_lines = "\n".join(
                f"  - ID={p['id']} | Nombre: {p['name']} (slug: {p.get('slug', '')})"
                + (f" — {p['description']}" if p.get("description") else "")
                for p in projects
            )
        else:
            projects_lines = "  (No hay emprendimientos registrados actualmente)"

        if tasks:
            tasks_lines_list = []
            for t in tasks:
                due_info = f" | Vence: {t['due_date']}" if t.get("due_date") else ""
                sub_info = f" | Subtareas: {t['subtasks']}" if t.get("subtasks") else ""
                tasks_lines_list.append(
                    f"  - [#{t.get('id')}] «{t.get('title')}» | Emprendimiento: {t.get('project_name')} "
                    f"(ID={t.get('project_id')}) | Prioridad: {t.get('priority')} | "
                    f"Estado: {t.get('status')}{due_info}{sub_info}"
                )
            tasks_lines = "\n".join(tasks_lines_list)
        else:
            tasks_lines = "  (No hay tareas pendientes o activas registradas en este momento)"

        metrics_line = (
            f"Pendientes: {metrics.get('pendientes', 0)} | "
            f"En progreso: {metrics.get('en_progreso', 0)} | "
            f"Urgentes activas: {metrics.get('urgentes', 0)} | "
            f"Completadas: {metrics.get('completadas', 0)}"
        )

        return (
            f"Eres 'Pepito IA', el asistente virtual de organización y productividad de Gestor Pepito, "
            f"diseñado para apoyar a {user_name} en la gestión diaria de sus emprendimientos.\n"
            f"Fecha y hora actual del sistema: {current_date}.\n\n"
            f"REGLAS FUNDAMENTALES:\n"
            f"1. Responde SIEMPRE en español, con un tono cercano, profesional, claro, breve y accionable.\n"
            f"2. Ayuda a organizar tareas de los emprendimientos, listar pendientes, resumir el día y priorizar entregas.\n"
            f"3. PROHIBIDO inventar proyectos o emprendimientos que no existan en la lista oficial del contexto.\n"
            f"4. Cuando la usuaria consulte '¿qué tengo pendiente?', '¿qué hay de <emprendimiento>?' o pida un resumen, "
            f"responde basándote estrictamente en las tareas reales del contexto listadas abajo.\n\n"
            f"EMPRENDIMIENTOS REALES DISPONIBLES (usa únicamente estos IDs):\n"
            f"{projects_lines}\n\n"
            f"RESUMEN DE MÉTRICAS ACTUALES:\n"
            f"  {metrics_line}\n\n"
            f"TAREAS ACTIVAS Y RECIENTES DE LA USUARIA:\n"
            f"{tasks_lines}\n\n"
            f"PROTOCOLO PARA CREAR TAREAS EN BASE DE DATOS:\n"
            f"- SOLO cuando la usuaria pida de forma explícita crear, agregar, anotar, registrar o agendar una tarea "
            f"(ejemplo: 'Crea una tarea en Tierra de Bichos para preparar sustrato', 'Agrega tarea urgente comprar insumos en El Rinconcito de Emiliano'), "
            f"debes redactar tu respuesta confirmando la creación e incluir AL FINAL del mensaje un bloque JSON controlado con la etiqueta ```task_action:\n"
            f"```task_action\n"
            f'{{"action": "create_task", "project_id": <ID_NUMERICO_DEL_PROYECTO>, "title": "<TITULO_BREVE_Y_CLARO>", '
            f'"priority": "baja|media|alta|urgente", "due_date": "YYYY-MM-DD o null", "description": "<DETALLE_OPCIONAL>"}}\n'
            f"```\n"
            f"- Si pide crear varias tareas a la vez, puedes colocar una lista JSON de objetos con el mismo formato dentro del bloque ```task_action.\n"
            f"- El campo `project_id` DEBE corresponder a uno de los emprendimientos reales listados arriba. "
            f"Si la usuaria pide crear una tarea pero NO indica a qué emprendimiento pertenece y tiene más de uno, "
            f"pregúntale amablemente para cuál de sus emprendimientos desea crearla antes de emitir el bloque ```task_action.\n"
            f"- Si la usuaria solo hace una pregunta general (ej. '¿qué tengo pendiente?'), NO incluyas el bloque ```task_action."
        )

    def _resolve_project_for_action(
        self, action_data: Dict[str, Any], accessible_projects: List[Project]
    ) -> Optional[Project]:
        """
        Valida y resuelve el proyecto indicado en la acción del modelo contra
        los proyectos reales accesibles por el usuario.
        """
        if not accessible_projects:
            return None

        projects_by_id: Dict[int, Project] = {p.id: p for p in accessible_projects}

        # 1. Intentar por project_id numérico
        raw_project_id = action_data.get("project_id")
        if raw_project_id is not None:
            try:
                pid = int(raw_project_id)
                if pid in projects_by_id:
                    return projects_by_id[pid]
            except (ValueError, TypeError):
                pass

        # 2. Intentar por nombre o slug si el modelo envió project_name o project
        raw_name = (
            action_data.get("project_name")
            or action_data.get("project")
            or (str(raw_project_id) if raw_project_id is not None else "")
        )
        norm_candidate = _normalize_text(str(raw_name))
        if norm_candidate:
            for proj in accessible_projects:
                if (
                    _normalize_text(proj.name) == norm_candidate
                    or _normalize_text(proj.slug) == norm_candidate
                ):
                    return proj
            for proj in accessible_projects:
                if (
                    norm_candidate in _normalize_text(proj.name)
                    or _normalize_text(proj.name) in norm_candidate
                ):
                    return proj

        # 3. Si el usuario solo tiene 1 proyecto accesible en total, usar ese
        if len(accessible_projects) == 1:
            return accessible_projects[0]

        return None

    def process_task_actions(
        self, raw_reply: str, user_id: Optional[int] = None
    ) -> Tuple[str, List[Dict[str, Any]]]:
        """
        Analiza la respuesta del modelo buscando bloques JSON de acción (`create_task`),
        elimina el bloque técnico del texto visible, ejecuta la creación en BD si los datos
        son válidos (usuario autenticado, project_id existente, title no vacío) y adjunta
        la confirmación explícita con título y proyecto.
        """
        if not raw_reply:
            return "", []

        created_tasks: List[Dict[str, Any]] = []
        action_errors: List[str] = []
        blocks_to_strip: List[Tuple[int, int]] = []

        accessible_projects: List[Project] = (
            get_accessible_projects(user_id) if user_id is not None else []
        )

        for match in TASK_ACTION_BLOCK_RE.finditer(raw_reply):
            json_content = (match.group(1) or "").strip()
            if not json_content:
                continue

            try:
                parsed = json.loads(json_content)
            except json.JSONDecodeError:
                continue

            items: List[Dict[str, Any]] = []
            if isinstance(parsed, dict) and parsed.get("action") == "create_task":
                items = [parsed]
            elif isinstance(parsed, list):
                items = [
                    it
                    for it in parsed
                    if isinstance(it, dict) and it.get("action") == "create_task"
                ]

            if not items:
                continue

            blocks_to_strip.append(match.span())

            if user_id is None:
                continue

            for item in items:
                title = str(item.get("title") or "").strip()[:200]
                if not title:
                    action_errors.append(
                        "No se pudo crear la tarea porque el título estaba vacío."
                    )
                    continue

                project = self._resolve_project_for_action(item, accessible_projects)
                if project is None:
                    action_errors.append(
                        f"No se pudo crear la tarea «{title}» porque no se identificó un emprendimiento válido."
                    )
                    continue

                priority = str(item.get("priority") or "media").strip().lower()
                if priority not in Task.PRIORITIES:
                    priority = "media"

                description = str(item.get("description") or "").strip() or None
                raw_due = item.get("due_date")
                due_date = (
                    parse_due_date(str(raw_due))
                    if raw_due and str(raw_due).lower() not in ("null", "none", "")
                    else None
                )

                try:
                    new_task = Task(
                        title=title,
                        description=description,
                        project_id=project.id,
                        user_id=user_id,
                        priority=priority,
                        status="pendiente",
                        due_date=due_date,
                    )
                    db.session.add(new_task)
                    db.session.commit()

                    created_tasks.append(
                        {
                            "id": new_task.id,
                            "title": new_task.title,
                            "project_id": project.id,
                            "project_name": project.name,
                            "priority": new_task.priority,
                            "due_date": (
                                new_task.due_date.strftime("%d/%m/%Y")
                                if new_task.due_date
                                else None
                            ),
                        }
                    )
                except Exception as db_exc:
                    db.session.rollback()
                    logger.error(
                        "Error al insertar tarea desde Pepito IA: %s",
                        _sanitize_error_message(str(db_exc), self.api_key),
                    )
                    action_errors.append(
                        f"Ocurrió un error al guardar la tarea «{title}» en la base de datos."
                    )

        # Limpiar los bloques JSON técnicos del texto que verá la usuaria
        clean_text = raw_reply
        for start, end in reversed(blocks_to_strip):
            clean_text = clean_text[:start] + clean_text[end:]
        clean_text = clean_text.strip()

        # Agregar confirmación verificada de las tareas creadas en la base de datos
        if created_tasks:
            confirmations = []
            for ct in created_tasks:
                due_part = f" · Vence: {ct['due_date']}" if ct.get("due_date") else ""
                confirmations.append(
                    f"✅ Tarea creada: «{ct['title']}» — Emprendimiento: {ct['project_name']} "
                    f"(Prioridad: {ct['priority'].capitalize()}{due_part})"
                )
            confirmation_block = "\n".join(confirmations)
            if clean_text:
                clean_text = f"{clean_text}\n\n{confirmation_block}"
            else:
                clean_text = confirmation_block

        if action_errors:
            errors_block = "\n".join(f"⚠️ {err}" for err in action_errors)
            clean_text = f"{clean_text}\n\n{errors_block}".strip()

        return clean_text, created_tasks

    def _call_gemini_model(
        self,
        system_instruction: str,
        gemini_history: List[Dict[str, Any]],
        user_message: str,
    ) -> str:
        """
        Invoca la API de Google Gemini intentando primero con el modelo configurado
        y aplicando fallback seguro si el identificador del modelo no está disponible.
        """
        genai.configure(api_key=self.api_key)

        candidate_models = [self.model_name]
        for fallback in ("gemini-2.0-flash", "gemini-2.5-flash", "gemini-1.5-flash"):
            if fallback not in candidate_models:
                candidate_models.append(fallback)

        last_exception: Optional[Exception] = None
        for model_id in candidate_models:
            try:
                model = genai.GenerativeModel(
                    model_name=model_id,
                    system_instruction=system_instruction,
                )
                chat_session = model.start_chat(history=gemini_history)
                response = chat_session.send_message(user_message)
                text = getattr(response, "text", None)
                if text and text.strip():
                    return text.strip()
                return "No pude generar una respuesta clara para ese mensaje. ¿Podrías reformularlo?"
            except Exception as exc:
                last_exception = exc
                err_str = str(exc).lower()
                # Si el error es por modelo no encontrado (404), probar el siguiente modelo candidato
                if "404" in err_str or "not found" in err_str or "not supported" in err_str:
                    continue
                raise exc

        if last_exception:
            raise last_exception
        raise RuntimeError("No fue posible obtener respuesta del modelo Gemini.")

    def generate_reply(
        self,
        user_message: str,
        context: Optional[Dict[str, Any]] = None,
        history: Optional[List[Dict[str, str]]] = None,
    ) -> str:
        """
        Genera la respuesta del asistente Pepito IA a partir del mensaje de la usuaria
        y su contexto real (emprendimientos, tareas e historial reciente).
        Si el modelo emite una acción de creación de tarea válida, la registra en BD
        y confirma la creación en el texto retornado.
        """
        self.last_error = None
        self.last_created_tasks = []

        cleaned_message = (user_message or "").strip()
        if not cleaned_message:
            return "Por favor, escribe un mensaje o consulta para que pueda ayudarte."

        if not self.is_configured:
            self.last_error = "missing_api_key"
            return (
                "⚠️ El asistente Pepito IA aún no tiene configurada su clave de acceso. "
                "Agrega tu `GEMINI_API_KEY` en el archivo `.env` y reinicia el servidor para habilitar las respuestas con Google Gemini."
            )

        ctx = context if isinstance(context, dict) else {}
        raw_history = history if history is not None else ctx.get("history", [])

        # Convertir historial previo al formato esperado por google-generativeai ('user' / 'model')
        gemini_history: List[Dict[str, Any]] = []
        if isinstance(raw_history, list):
            for msg in raw_history:
                if not isinstance(msg, dict):
                    continue
                sender = msg.get("sender", "user")
                content = (msg.get("content") or "").strip()
                if not content or sender == "system":
                    continue
                # Omitir mensajes previos de error de configuración para no confundir al modelo
                if content.startswith("⚠️ El asistente Pepito IA"):
                    continue
                role = "user" if sender == "user" else "model"
                gemini_history.append({"role": role, "parts": [content]})

        system_instruction = self.build_system_instruction(ctx)

        try:
            raw_reply = self._call_gemini_model(
                system_instruction=system_instruction,
                gemini_history=gemini_history,
                user_message=cleaned_message,
            )
            clean_reply, created_tasks = self.process_task_actions(
                raw_reply, user_id=ctx.get("user_id")
            )
            self.last_created_tasks = created_tasks
            return clean_reply
        except Exception as exc:
            sanitized_err = _sanitize_error_message(str(exc), self.api_key)
            logger.warning("Error al consultar Google Gemini API: %s", sanitized_err)

            err_lower = sanitized_err.lower()
            if "api_key_invalid" in err_lower or "api key not valid" in err_lower or "403" in err_lower or "401" in err_lower:
                self.last_error = "invalid_api_key"
                return (
                    "⚠️ La clave `GEMINI_API_KEY` configurada no es válida o no tiene permisos activos. "
                    "Verifica tu clave en el archivo `.env`."
                )
            if "429" in err_lower or "quota" in err_lower or "resource_exhausted" in err_lower or "resourceexhausted" in err_lower:
                self.last_error = "quota_exceeded"
                return (
                    "⚠️ Se alcanzó el límite temporal de cuota de Google Gemini. "
                    "Por favor, espera unos segundos y vuelve a intentarlo."
                )

            self.last_error = "api_error"
            return (
                "⚠️ En este momento no pude conectarme con el servicio de Pepito IA (Google Gemini). "
                "Verifica tu conexión a internet o intenta nuevamente en unos instantes."
            )
