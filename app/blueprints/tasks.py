"""
Blueprint de Tareas (tasks).
Implementa el CRUD completo de tareas del usuario autenticado:
listar con filtros (proyecto y estado), crear, editar, cambiar estado/completar y eliminar.
"""
from datetime import datetime
from typing import Optional
from flask import Blueprint, render_template, request, redirect, url_for, flash, abort
from flask_login import login_required, current_user
from app.extensions import db
from app.models import Task, Project
from app.blueprints.projects import get_accessible_projects

tasks_bp = Blueprint("tasks", __name__)


def parse_due_date(date_str: Optional[str]) -> Optional[datetime]:
    """
    Convierte una cadena de fecha ('YYYY-MM-DD' o 'YYYY-MM-DDTHH:MM') en objeto datetime.
    Devuelve None si la cadena está vacía o no tiene un formato válido.
    """
    if not date_str:
        return None
    date_str = date_str.strip()
    for fmt in ("%Y-%m-%dT%H:%M", "%Y-%m-%d"):
        try:
            return datetime.strptime(date_str, fmt)
        except ValueError:
            continue
    return None


def get_user_task_or_404(task_id: int, user_id: int) -> Task:
    """Obtiene una tarea perteneciente al usuario autenticado o lanza 404."""
    task = Task.query.filter_by(id=task_id, user_id=user_id).first()
    if not task:
        abort(404)
    return task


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
    """Crea una nueva tarea asociada a un proyecto del usuario."""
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

        if not title:
            flash("El título de la tarea es obligatorio.", "warning")
            return render_template(
                "tasks/form.html",
                page_title="Nueva Tarea",
                projects=projects,
                priorities=Task.PRIORITIES,
                statuses=Task.STATUSES,
                form_data=request.form,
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
        is_edit=False,
    )


@tasks_bp.route("/<int:task_id>/edit", methods=["GET", "POST"])
@login_required
def edit_task(task_id: int):
    """Edita una tarea existente del usuario autenticado."""
    task = get_user_task_or_404(task_id, current_user.id)
    projects = get_accessible_projects(current_user.id)

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip() or None
        project_id = request.form.get("project_id", type=int)
        priority = request.form.get("priority", task.priority).strip()
        status = request.form.get("status", task.status).strip()
        due_date_raw = request.form.get("due_date", "").strip()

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
                is_edit=True,
            )

        task.title = title
        task.description = description
        task.project_id = project_id
        task.priority = priority
        task.status = status
        task.due_date = due_date
        db.session.commit()

        flash(f"Tarea '{task.title}' actualizada correctamente.", "success")
        return redirect(url_for("tasks.list_tasks"))

    return render_template(
        "tasks/form.html",
        page_title=f"Editar Tarea: {task.title}",
        task=task,
        projects=projects,
        priorities=Task.PRIORITIES,
        statuses=Task.STATUSES,
        form_data={},
        is_edit=True,
    )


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
    task_title = task.title
    db.session.delete(task)
    db.session.commit()
    flash(f"Tarea '{task_title}' eliminada.", "info")

    next_url = request.form.get("next") or request.referrer
    if next_url:
        return redirect(next_url)
    return redirect(url_for("tasks.list_tasks"))
