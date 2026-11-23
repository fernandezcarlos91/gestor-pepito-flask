"""
Blueprint de Tareas (tasks).
Implementa el CRUD completo de tareas y subtareas (checklist interactivo) del usuario autenticado:
listar con filtros (proyecto y estado), crear, editar, gestionar subtareas, cambiar estado y eliminar.
"""
from datetime import datetime
from typing import Any, Dict, List, Optional
from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    abort,
    jsonify,
)
from flask_login import login_required, current_user
from app.extensions import db
from app.models import Task, Subtask, Project
from app.blueprints.projects import get_accessible_projects
from app.services.google_calendar import GoogleCalendarService

tasks_bp = Blueprint("tasks", __name__)


def parse_due_date(date_str: Optional[str]) -> Optional[datetime]:
    """
    Convierte una cadena de fecha/hora en objeto datetime.
    Soporta múltiples formatos ISO y estándar:
    - 'YYYY-MM-DDTHH:MM:SS' / 'YYYY-MM-DD HH:MM:SS'
    - 'YYYY-MM-DDTHH:MM' / 'YYYY-MM-DD HH:MM'
    - 'YYYY-MM-DD'
    - 'DD/MM/YYYY HH:MM' / 'DD/MM/YYYY'
    - 'DD-MM-YYYY'
    Devuelve None si la cadena está vacía o no tiene un formato válido.
    """
    if not date_str:
        return None
    cleaned = str(date_str).strip().replace("Z", "")
    if cleaned.lower() in ("null", "none", "undefined", ""):
        return None

    formats = (
        "%Y-%m-%dT%H:%M:%S",
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%dT%H:%M",
        "%Y-%m-%d %H:%M",
        "%Y-%m-%d",
        "%d/%m/%Y %H:%M",
        "%d/%m/%Y",
        "%d-%m-%Y %H:%M",
        "%d-%m-%Y",
    )
    for fmt in formats:
        try:
            return datetime.strptime(cleaned, fmt)
        except ValueError:
            continue
    return None


def get_user_task_or_404(task_id: int, user_id: int) -> Task:
    """Obtiene una tarea perteneciente al usuario autenticado o lanza 404."""
    task = Task.query.filter_by(id=task_id, user_id=user_id).first()
    if not task:
        abort(404)
    return task


def get_user_subtask_or_404(
    subtask_id: int, user_id: int, task_id: Optional[int] = None
) -> Subtask:
    """
    Obtiene una subtarea verificando que pertenezca a una tarea del usuario autenticado.
    Si se especifica task_id, valida además que coincida con la tarea padre.
    """
    subtask = (
        Subtask.query.join(Task, Subtask.task_id == Task.id)
        .filter(Subtask.id == subtask_id, Task.user_id == user_id)
        .first()
    )
    if not subtask:
        abort(404)
    if task_id is not None and subtask.task_id != task_id:
        abort(404)
    return subtask


def parse_subtasks_from_form(
    form_data: Any, existing_task: Optional[Task] = None
) -> List[Dict[str, Any]]:
    """
    Extrae las subtareas enviadas desde el formulario dinámico de creación/edición,
    conservando su orden (sort_order) y estado de completitud (is_completed).
    """
    raw_titles = form_data.getlist("subtask_title")
    if not raw_titles:
        raw_titles = (
            form_data.getlist("subtask_titles")
            or form_data.getlist("subtask_titles[]")
            or form_data.getlist("subtasks")
        )

    raw_ids = form_data.getlist("subtask_id")
    raw_completed = form_data.getlist("subtask_completed")

    existing_by_id: Dict[int, Subtask] = {}
    existing_by_title: Dict[str, bool] = {}
    if existing_task is not None:
        for sub in existing_task.ordered_subtasks:
            existing_by_id[sub.id] = sub
            existing_by_title[sub.title.strip().lower()] = sub.is_completed

    parsed: List[Dict[str, Any]] = []
    for idx, raw_title in enumerate(raw_titles):
        clean_title = (raw_title or "").strip()
        if not clean_title:
            continue
        clean_title = clean_title[:200]

        sub_id: Optional[int] = None
        if idx < len(raw_ids) and raw_ids[idx].strip().isdigit():
            candidate_id = int(raw_ids[idx].strip())
            if candidate_id in existing_by_id:
                sub_id = candidate_id

        if idx < len(raw_completed) and raw_completed[idx].strip() != "":
            comp_val = raw_completed[idx].strip().lower()
            is_completed = comp_val in ("1", "true", "on", "yes", "si", "sí")
        elif sub_id is not None and sub_id in existing_by_id:
            is_completed = existing_by_id[sub_id].is_completed
        else:
            is_completed = existing_by_title.get(clean_title.lower(), False)

        parsed.append(
            {
                "id": sub_id,
                "title": clean_title,
                "is_completed": is_completed,
                "sort_order": len(parsed),
            }
        )

    return parsed


def sync_task_subtasks(task: Task, parsed_subtasks: List[Dict[str, Any]]) -> None:
    """
    Sincroniza las subtareas de una tarea en la tabla `subtasks` respetando `sort_order`.
    Actualiza las existentes por ID, crea las nuevas y elimina las descartadas.
    """
    existing_map: Dict[int, Subtask] = {
        sub.id: sub for sub in task.ordered_subtasks
    }
    kept_ids = set()

    for order_idx, item in enumerate(parsed_subtasks):
        sub_id = item.get("id")
        title = item["title"]
        is_completed = bool(item.get("is_completed", False))

        if sub_id and sub_id in existing_map:
            sub_obj = existing_map[sub_id]
            sub_obj.title = title
            sub_obj.is_completed = is_completed
            sub_obj.sort_order = order_idx
            kept_ids.add(sub_id)
        else:
            new_sub = Subtask(
                task_id=task.id,
                title=title,
                is_completed=is_completed,
                sort_order=order_idx,
            )
            db.session.add(new_sub)

    for old_id, old_sub in existing_map.items():
        if old_id not in kept_ids:
            db.session.delete(old_sub)


@tasks_bp.route("/")
@login_required
def list_tasks():
    """
    Lista las tareas del usuario autenticado con filtros opcionales
    por emprendimiento (project_id) y por estado (status).
    """
    projects = get_accessible_projects(current_user.id)
    selected_project_id = request.args.get("project_id", type=int)
    selected_status = request.args.get("status", "").strip()

    query = Task.query.filter_by(user_id=current_user.id)

    if selected_project_id:
        query = query.filter(Task.project_id == selected_project_id)

    if selected_status and selected_status in Task.STATUSES:
        query = query.filter(Task.status == selected_status)

    # Ordenar: primero las no completadas, luego por fecha de vencimiento y fecha de creación
    tasks = query.order_by(
        Task.status == "completada",
        Task.due_date.is_(None),
        Task.due_date.asc(),
        Task.created_at.desc(),
    ).all()

    return render_template(
        "tasks/index.html",
        page_title="Gestión de Tareas",
        tasks=tasks,
        projects=projects,
        selected_project_id=selected_project_id,
        selected_status=selected_status,
        statuses=Task.STATUSES,
        priorities=Task.PRIORITIES,
    )


@tasks_bp.route("/create", methods=["GET", "POST"])
@login_required
def create_task():
    """Crea una nueva tarea asociada a un proyecto del usuario junto con sus subtareas."""
    projects = get_accessible_projects(current_user.id)
    if not projects:
        flash("Primero debes crear al menos un emprendimiento para registrar tareas.", "warning")
        return redirect(url_for("projects.create_project"))

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip() or None
        project_id = request.form.get("project_id", type=int)
        priority = request.form.get("priority", "media").strip()
        status = request.form.get("status", "pendiente").strip()
        due_date_raw = request.form.get("due_date", "").strip()
        subtasks_payload = parse_subtasks_from_form(request.form)

        if not title:
            flash("El título de la tarea es obligatorio.", "warning")
            return render_template(
                "tasks/form.html",
                page_title="Nueva Tarea",
                projects=projects,
                priorities=Task.PRIORITIES,
                statuses=Task.STATUSES,
                form_data=request.form,
                subtasks_data=subtasks_payload,
                is_edit=False,
            )

        # Validar que el proyecto seleccionado exista y sea accesible
        valid_project_ids = {p.id for p in projects}
        if not project_id or project_id not in valid_project_ids:
            flash("Selecciona un emprendimiento válido para la tarea.", "warning")
            return render_template(
                "tasks/form.html",
                page_title="Nueva Tarea",
                projects=projects,
                priorities=Task.PRIORITIES,
                statuses=Task.STATUSES,
                form_data=request.form,
                subtasks_data=subtasks_payload,
                is_edit=False,
            )

        if priority not in Task.PRIORITIES:
            priority = "media"
        if status not in Task.STATUSES:
            status = "pendiente"

        due_date = parse_due_date(due_date_raw)
        if due_date_raw and due_date is None:
            flash("El formato de la fecha de vencimiento no es válido.", "warning")
            return render_template(
                "tasks/form.html",
                page_title="Nueva Tarea",
                projects=projects,
                priorities=Task.PRIORITIES,
                statuses=Task.STATUSES,
                form_data=request.form,
                subtasks_data=subtasks_payload,
                is_edit=False,
            )

        new_task = Task(
            title=title,
            description=description,
            project_id=project_id,
            user_id=current_user.id,
            priority=priority,
            status=status,
            due_date=due_date,
        )
        db.session.add(new_task)
        db.session.flush()

        sync_task_subtasks(new_task, subtasks_payload)

        # Sincronización automática con Google Calendar si la tarea tiene vencimiento y el usuario está vinculado
        if new_task.due_date and current_user.google_refresh_token:
            try:
                gcal = GoogleCalendarService(current_user.google_refresh_token)
                event_id = gcal.sync_task_event(new_task)
                if event_id:
                    new_task.google_event_id = event_id
                    new_task.sync_pending = False
                else:
                    new_task.sync_pending = True
            except Exception:
                new_task.sync_pending = True

        db.session.commit()

        flash(f"Tarea '{new_task.title}' creada correctamente.", "success")
        return redirect(url_for("tasks.list_tasks"))

    # Permitir preseleccionar proyecto desde query string (?project_id=...)
    preselected_project = request.args.get("project_id", type=int)
    initial_data = {"project_id": preselected_project} if preselected_project else {}

    return render_template(
        "tasks/form.html",
        page_title="Nueva Tarea",
        projects=projects,
        priorities=Task.PRIORITIES,
        statuses=Task.STATUSES,
        form_data=initial_data,
        subtasks_data=[],
        is_edit=False,
    )


@tasks_bp.route("/<int:task_id>/edit", methods=["GET", "POST"])
@login_required
def edit_task(task_id: int):
    """Edita una tarea existente del usuario autenticado y sincroniza sus subtareas."""
    task = get_user_task_or_404(task_id, current_user.id)
    projects = get_accessible_projects(current_user.id)

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip() or None
        project_id = request.form.get("project_id", type=int)
        priority = request.form.get("priority", task.priority).strip()
        status = request.form.get("status", task.status).strip()
        due_date_raw = request.form.get("due_date", "").strip()
        subtasks_payload = parse_subtasks_from_form(request.form, existing_task=task)

        if not title:
            flash("El título de la tarea es obligatorio.", "warning")
            return render_template(
                "tasks/form.html",
                page_title=f"Editar Tarea: {task.title}",
                task=task,
                projects=projects,
                priorities=Task.PRIORITIES,
                statuses=Task.STATUSES,
                form_data=request.form,
                subtasks_data=subtasks_payload,
                is_edit=True,
            )

        valid_project_ids = {p.id for p in projects}
        if not project_id or project_id not in valid_project_ids:
            flash("Selecciona un emprendimiento válido.", "warning")
            return render_template(
                "tasks/form.html",
                page_title=f"Editar Tarea: {task.title}",
                task=task,
                projects=projects,
                priorities=Task.PRIORITIES,
                statuses=Task.STATUSES,
                form_data=request.form,
                subtasks_data=subtasks_payload,
                is_edit=True,
            )

        if priority not in Task.PRIORITIES:
            priority = task.priority
        if status not in Task.STATUSES:
            status = task.status

        due_date = parse_due_date(due_date_raw)
        if due_date_raw and due_date is None:
            flash("El formato de la fecha de vencimiento no es válido.", "warning")
            return render_template(
                "tasks/form.html",
                page_title=f"Editar Tarea: {task.title}",
                task=task,
                projects=projects,
                priorities=Task.PRIORITIES,
                statuses=Task.STATUSES,
                form_data=request.form,
                subtasks_data=subtasks_payload,
                is_edit=True,
            )

        task.title = title
        task.description = description
        task.project_id = project_id
        task.priority = priority
        task.status = status
        task.due_date = due_date

        sync_task_subtasks(task, subtasks_payload)

        # Sincronización automática con Google Calendar al editar tarea
        if task.due_date and current_user.google_refresh_token:
            try:
                gcal = GoogleCalendarService(current_user.google_refresh_token)
                event_id = gcal.sync_task_event(task)
                if event_id:
                    task.google_event_id = event_id
                    task.sync_pending = False
                else:
                    task.sync_pending = True
            except Exception:
                task.sync_pending = True
        elif not task.due_date and task.google_event_id and current_user.google_refresh_token:
            # Si se removió la fecha de vencimiento, intentar eliminar evento de Google Calendar
            try:
                gcal = GoogleCalendarService(current_user.google_refresh_token)
                gcal.delete_task_event(task.google_event_id)
            except Exception:
                pass
            task.google_event_id = None
            task.sync_pending = False

        db.session.commit()

        flash(f"Tarea '{task.title}' actualizada correctamente.", "success")
        return redirect(url_for("tasks.list_tasks"))

    initial_subtasks = [
        {
            "id": sub.id,
            "title": sub.title,
            "is_completed": sub.is_completed,
            "sort_order": sub.sort_order,
        }
        for sub in task.ordered_subtasks
    ]

    return render_template(
        "tasks/form.html",
        page_title=f"Editar Tarea: {task.title}",
        task=task,
        projects=projects,
        priorities=Task.PRIORITIES,
        statuses=Task.STATUSES,
        form_data={},
        subtasks_data=initial_subtasks,
        is_edit=True,
    )


@tasks_bp.route("/subtasks/<int:subtask_id>/toggle", methods=["POST"])
@tasks_bp.route("/<int:task_id>/subtasks/<int:subtask_id>/toggle", methods=["POST"])
@login_required
def toggle_subtask(subtask_id: int, task_id: Optional[int] = None):
    """
    Alterna o actualiza el estado `is_completed` de una subtarea individual.
    Soporta tanto peticiones AJAX (JSON) como envío tradicional de formulario con redirección fluida.
    """
    subtask = get_user_subtask_or_404(subtask_id, current_user.id, task_id=task_id)
    task = subtask.task

    explicit_state: Optional[bool] = None
    if request.is_json:
        payload = request.get_json(silent=True) or {}
        if "is_completed" in payload:
            explicit_state = bool(payload["is_completed"])
    elif "is_completed" in request.form:
        val = request.form.get("is_completed", "").strip().lower()
        if val in ("1", "true", "on", "yes"):
            explicit_state = True
        elif val in ("0", "false", "off", "no"):
            explicit_state = False

    if explicit_state is not None:
        subtask.is_completed = explicit_state
    else:
        subtask.is_completed = not subtask.is_completed

    db.session.commit()

    completed_count = task.subtasks_completed
    total_count = task.subtasks_total
    progress_percent = task.subtasks_progress_percent

    wants_json = (
        request.is_json
        or request.headers.get("X-Requested-With") == "XMLHttpRequest"
        or "application/json" in request.headers.get("Accept", "")
    )
    if wants_json:
        return jsonify(
            {
                "ok": True,
                "subtask_id": subtask.id,
                "task_id": task.id,
                "is_completed": subtask.is_completed,
                "completed_count": completed_count,
                "total_count": total_count,
                "progress_percent": progress_percent,
                "summary_text": f"{completed_count}/{total_count} completadas",
            }
        )

    next_url = request.form.get("next") or request.referrer
    if next_url:
        return redirect(next_url)
    return redirect(url_for("tasks.list_tasks"))


@tasks_bp.route("/<int:task_id>/subtasks/add", methods=["POST"])
@login_required
def add_subtask(task_id: int):
    """Agrega rápidamente una subtarea al final del checklist de una tarea existente."""
    task = get_user_task_or_404(task_id, current_user.id)
    title = ""
    if request.is_json:
        payload = request.get_json(silent=True) or {}
        title = str(payload.get("title", "")).strip()
    else:
        title = request.form.get("title", "").strip()

    if not title:
        if (
            request.is_json
            or request.headers.get("X-Requested-With") == "XMLHttpRequest"
        ):
            return jsonify({"ok": False, "error": "El título de la subtarea es obligatorio."}), 400
        flash("Escribe un título para agregar la subtarea.", "warning")
        return redirect(request.referrer or url_for("tasks.list_tasks"))

    existing_subtasks = task.ordered_subtasks
    next_order = (existing_subtasks[-1].sort_order + 1) if existing_subtasks else 0

    new_sub = Subtask(
        task_id=task.id,
        title=title[:200],
        is_completed=False,
        sort_order=next_order,
    )
    db.session.add(new_sub)
    db.session.commit()

    if (
        request.is_json
        or request.headers.get("X-Requested-With") == "XMLHttpRequest"
        or "application/json" in request.headers.get("Accept", "")
    ):
        completed_count = task.subtasks_completed
        total_count = task.subtasks_total
        return jsonify(
            {
                "ok": True,
                "subtask": {
                    "id": new_sub.id,
                    "task_id": task.id,
                    "title": new_sub.title,
                    "is_completed": new_sub.is_completed,
                    "sort_order": new_sub.sort_order,
                    "toggle_url": url_for("tasks.toggle_subtask", subtask_id=new_sub.id),
                },
                "completed_count": completed_count,
                "total_count": total_count,
                "progress_percent": task.subtasks_progress_percent,
                "summary_text": f"{completed_count}/{total_count} completadas",
            }
        )

    next_url = request.form.get("next") or request.referrer
    if next_url:
        return redirect(next_url)
    return redirect(url_for("tasks.list_tasks"))


@tasks_bp.route("/<int:task_id>/status", methods=["POST"])
@login_required
def change_status(task_id: int):
    """
    Acción rápida para marcar una tarea como completada o cambiar su estado
    directamente desde el listado de tareas o el dashboard.
    """
    task = get_user_task_or_404(task_id, current_user.id)
    new_status = request.form.get("status", "").strip()

    if new_status in Task.STATUSES:
        task.status = new_status
    else:
        # Si no se especifica estado, alterna entre completada y pendiente
        task.status = "pendiente" if task.status == "completada" else "completada"

    db.session.commit()
    flash(
        f"Estado de '{task.title}' actualizado a '{task.status.replace('_', ' ')}'.",
        "success",
    )

    next_url = request.form.get("next") or request.referrer
    if next_url:
        return redirect(next_url)
    return redirect(url_for("tasks.list_tasks"))


@tasks_bp.route("/<int:task_id>/delete", methods=["POST"])
@login_required
def delete_task(task_id: int):
    """Elimina una tarea perteneciente al usuario autenticado."""
    task = get_user_task_or_404(task_id, current_user.id)
    # Si la tarea tenía evento en Google Calendar y el usuario está vinculado, intentar eliminarlo
    if task.google_event_id and current_user.google_refresh_token:
        try:
            gcal = GoogleCalendarService(current_user.google_refresh_token)
            gcal.delete_task_event(task.google_event_id)
        except Exception:
            pass

    task_title = task.title
    db.session.delete(task)
    db.session.commit()
    flash(f"Tarea '{task_title}' eliminada.", "info")

    next_url = request.form.get("next") or request.referrer
    if next_url:
        return redirect(next_url)
    return redirect(url_for("tasks.list_tasks"))
