"""
Blueprint de Tareas y Subtareas (tasks).
Gestiona la creación, edición, cambio de estado/prioridad y subtareas.
"""
from flask import Blueprint, render_template

tasks_bp = Blueprint("tasks", __name__)


@tasks_bp.route("/")
def list_tasks():
    """Vista del listado general de tareas filtrables por emprendimiento y prioridad."""
    return render_template("base.html", page_title="Gestión de Tareas")
