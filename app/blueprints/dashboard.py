"""
Blueprint de Dashboard principal (dashboard).
Calcula métricas reales del usuario autenticado (tareas pendientes, en progreso,
completadas, urgentes/para hoy, próximas tareas y conteo por emprendimiento).
"""
from datetime import datetime, timezone
from sqlalchemy import case
from flask import Blueprint, render_template
from flask_login import login_required, current_user
from app.models import Task
from app.blueprints.projects import get_accessible_projects

dashboard_bp = Blueprint("dashboard", __name__)


@dashboard_bp.route("/")
@login_required
def index():
    """
    Vista principal del panel de control de Gestor Pepito con consultas reales a MySQL.
    """
    user_id = current_user.id
    projects = get_accessible_projects(user_id)

    # 1. Conteos por estado de las tareas del usuario
    pending_count = Task.query.filter_by(user_id=user_id, status="pendiente").count()
    in_progress_count = Task.query.filter_by(
        user_id=user_id, status="en_progreso"
    ).count()
    completed_count = Task.query.filter_by(
        user_id=user_id, status="completada"
    ).count()

    # 2. Tareas urgentes activas o que vencen hoy
    today_date = datetime.now(timezone.utc).date()
    today_start = datetime(today_date.year, today_date.month, today_date.day, 0, 0, 0)
    today_end = datetime(today_date.year, today_date.month, today_date.day, 23, 59, 59)

    urgent_count = Task.query.filter(
        Task.user_id == user_id,
        Task.status != "completada",
        Task.priority == "urgente",
    ).count()

    due_today_count = Task.query.filter(
        Task.user_id == user_id,
        Task.status != "completada",
        Task.due_date >= today_start,
        Task.due_date <= today_end,
    ).count()

    # 3. Lista corta de próximas tareas activas (orden: prioridad urgente/alta primero y luego due_date más cercana)
    priority_order = case(
        (Task.priority == "urgente", 1),
        (Task.priority == "alta", 2),
        (Task.priority == "media", 3),
        else_=4,
    )

    upcoming_tasks = (
        Task.query.filter(Task.user_id == user_id, Task.status != "completada")
        .order_by(
            priority_order.asc(),
            Task.due_date.is_(None).asc(),
            Task.due_date.asc(),
            Task.created_at.desc(),
        )
        .limit(6)
        .all()
    )

    # 4. Conteo de tareas pendientes (y en progreso) por cada emprendimiento
    project_Task_counts = {}
    for proj in projects:
        proj_pending = Task.query.filter(
            Task.project_id == proj.id,
            Task.user_id == user_id,
            Task.status == "pendiente",
        ).count()
        proj_in_progress = Task.query.filter(
            Task.project_id == proj.id,
            Task.user_id == user_id,
            Task.status == "en_progreso",
        ).count()
        proj_completed = Task.query.filter(
            Task.project_id == proj.id,
            Task.user_id == user_id,
            Task.status == "completada",
        ).count()
        project_Task_counts[proj.id] = {
            "pendiente": proj_pending,
            "en_progreso": proj_in_progress,
            "completada": proj_completed,
            "activas": proj_pending + proj_in_progress,
        }

    return render_template(
        "dashboard/index.html",
        page_title="Dashboard General",
        projects=projects,
        project_counts=project_Task_counts,
        pending_count=pending_count,
        in_progress_count=in_progress_count,
        completed_count=completed_count,
        urgent_count=urgent_count,
        due_today_count=due_today_count,
        upcoming_tasks=upcoming_tasks,
    )
