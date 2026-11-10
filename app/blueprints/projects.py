"""
Blueprint de Proyectos / Emprendimientos (projects).
Implementa el CRUD de proyectos (listar, crear, editar y eliminar con protección
contra borrado en cascada cuando existen tareas asociadas) y el catálogo de íconos
de Bootstrap Icons con retrocompatibilidad para los nombres del seed inicial.
"""
import re
import unicodedata
from typing import Optional, List, Dict
from flask import Blueprint, render_template, request, redirect, url_for, flash, abort
from flask_login import login_required, current_user
from app.extensions import db
from app.models import Project, Task

projects_bp = Blueprint("projects", __name__)

# Expresión regular para validar colores hexadecimales (#RRGGBB)
HEX_COLOR_RE = re.compile(r"^#[0-9A-Fa-f]{6}$")

# Mapeo de compatibilidad para los nombres del seed inicial hacia Bootstrap Icons
LEGACY_ICON_MAP: Dict[str, str] = {
    "UtensilsCrossed": "bi-cup-hot-fill",
    "Sprout": "bi-flower1",
    "PartyPopper": "bi-balloon-fill",
}

# Catálogo visual de 24 íconos de Bootstrap Icons para emprendimientos
PROJECT_ICON_CATALOG: List[Dict[str, str]] = [
    {"id": "bi-cup-hot-fill", "label": "Gastronomía"},
    {"id": "bi-cake2-fill", "label": "Repostería"},
    {"id": "bi-flower1", "label": "Plantas / Bichos"},
    {"id": "bi-tree-fill", "label": "Naturaleza"},
    {"id": "bi-balloon-fill", "label": "Fiesta / Eventos"},
    {"id": "bi-controller", "label": "Juegos"},
    {"id": "bi-shop", "label": "Tienda"},
    {"id": "bi-cart-fill", "label": "Ventas"},
    {"id": "bi-briefcase-fill", "label": "Negocio"},
    {"id": "bi-gift-fill", "label": "Regalos"},
    {"id": "bi-heart-fill", "label": "Bienestar"},
    {"id": "bi-star-fill", "label": "Destacado"},
    {"id": "bi-house-heart-fill", "label": "Hogar"},
    {"id": "bi-truck", "label": "Reparto"},
    {"id": "bi-book-fill", "label": "Educación"},
    {"id": "bi-tools", "label": "Taller"},
    {"id": "bi-camera-fill", "label": "Fotografía"},
    {"id": "bi-music-note-beamed", "label": "Música"},
    {"id": "bi-trophy-fill", "label": "Deporte"},
    {"id": "bi-palette-fill", "label": "Arte / Diseño"},
    {"id": "bi-lightbulb-fill", "label": "Ideas"},
    {"id": "bi-gem", "label": "Premium"},
    {"id": "bi-megaphone-fill", "label": "Difusión"},
    {"id": "bi-rocket-takeoff-fill", "label": "Innovación"},
]


def resolve_project_icon(icon_value: Optional[str]) -> str:
    """
    Convierte el valor de ícono almacenado en la base de datos en una clase
    válida de Bootstrap Icons. Mantiene compatibilidad con UtensilsCrossed,
    Sprout y PartyPopper.
    """
    if not icon_value:
        return "bi-briefcase-fill"
    cleaned = icon_value.strip()
    if cleaned in LEGACY_ICON_MAP:
        return LEGACY_ICON_MAP[cleaned]
    if cleaned.startswith("bi-"):
        return cleaned
    return "bi-briefcase-fill"


def generate_slug(text: str) -> str:
    """
    Genera un slug limpio en minúsculas y sin acentos a partir de un texto.
    Ejemplo: 'El Rinconcito de Emiliano' -> 'el-rinconcito-de-emiliano'
    """
    normalized = unicodedata.normalize("NFKD", text)
    ascii_text = normalized.encode("ascii", "ignore").decode("ascii")
    ascii_text = ascii_text.lower().strip()
    slug = re.sub(r"[^a-z0-9]+", "-", ascii_text).strip("-")
    return slug or "proyecto"


def get_accessible_projects(user_id: int):
    """Devuelve los proyectos pertenecientes al usuario o globales del sistema."""
    return (
        Project.query.filter(
            (Project.user_id == user_id) | (Project.user_id.is_(None))
        )
        .order_by(Project.id.asc())
        .all()
    )


def get_accessible_project_or_404(project_id: int, user_id: int) -> Project:
    """Obtiene un proyecto accesible por el usuario o lanza 404."""
    project = Project.query.filter(
        Project.id == project_id,
        (Project.user_id == user_id) | (Project.user_id.is_(None)),
    ).first()
    if not project:
        abort(404)
    return project


@projects_bp.route("/")
@login_required
def list_projects():
    """Lista todos los emprendimientos del usuario con conteo de sus tareas."""
    projects = get_accessible_projects(current_user.id)

    # Calcular conteo de tareas por proyecto para el usuario actual
    project_stats = {}
    for proj in projects:
        total_tasks = Task.query.filter_by(
            project_id=proj.id, user_id=current_user.id
        ).count()
        pending_tasks = Task.query.filter(
            Task.project_id == proj.id,
            Task.user_id == current_user.id,
            Task.status != "completada",
        ).count()
        # Total global de tareas asociadas al proyecto (para regla de borrado seguro)
        all_associated_tasks = proj.tasks.count()
        project_stats[proj.id] = {
            "total": total_tasks,
            "pending": pending_tasks,
            "all_associated": all_associated_tasks,
        }

    return render_template(
        "projects/index.html",
        page_title="Mis Emprendimientos",
        projects=projects,
        project_stats=project_stats,
    )


@projects_bp.route("/create", methods=["GET", "POST"])
@login_required
def create_project():
    """Crea un nuevo emprendimiento/proyecto asignando nombre, slug, color, ícono y descripción."""
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        raw_slug = request.form.get("slug", "").strip()
        color = request.form.get("color", "#6366F1").strip().upper()
        icon = resolve_project_icon(request.form.get("icon", "bi-briefcase-fill"))
        description = request.form.get("description", "").strip() or None

        if not name:
            flash("El nombre del proyecto es obligatorio.", "warning")
            return render_template(
                "projects/form.html",
                page_title="Nuevo Emprendimiento",
                form_data=request.form,
                icon_catalog=PROJECT_ICON_CATALOG,
                is_edit=False,
            )

        # Generar slug desde el nombre si viene vacío
        slug = generate_slug(raw_slug if raw_slug else name)

        # Validar color hexadecimal
        if not HEX_COLOR_RE.match(color):
            flash(
                "El color debe estar en formato hexadecimal válido (ej. #F59E0B).",
                "warning",
            )
            return render_template(
                "projects/form.html",
                page_title="Nuevo Emprendimiento",
                form_data=request.form,
                icon_catalog=PROJECT_ICON_CATALOG,
                is_edit=False,
            )

        # Verificar que el slug sea único
        existing = Project.query.filter_by(slug=slug).first()
        if existing:
            flash(
                f"Ya existe un proyecto con el identificador (slug) '{slug}'. Elige otro nombre o slug.",
                "danger",
            )
            return render_template(
                "projects/form.html",
                page_title="Nuevo Emprendimiento",
                form_data=request.form,
                icon_catalog=PROJECT_ICON_CATALOG,
                is_edit=False,
            )

        new_project = Project(
            name=name,
            slug=slug,
            color=color,
            icon=icon,
            description=description,
            user_id=current_user.id,
        )
        db.session.add(new_project)
        db.session.commit()

        flash(f"Emprendimiento '{new_project.name}' creado exitosamente.", "success")
        return redirect(url_for("projects.list_projects"))

    return render_template(
        "projects/form.html",
        page_title="Nuevo Emprendimiento",
        form_data={},
        icon_catalog=PROJECT_ICON_CATALOG,
        is_edit=False,
    )


@projects_bp.route("/<int:project_id>/edit", methods=["GET", "POST"])
@login_required
def edit_project(project_id: int):
    """Edita los datos de un emprendimiento existente."""
    project = get_accessible_project_or_404(project_id, current_user.id)

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        raw_slug = request.form.get("slug", "").strip()
        color = request.form.get("color", project.color).strip().upper()
        icon = resolve_project_icon(request.form.get("icon", project.icon))
        description = request.form.get("description", "").strip() or None

        if not name:
            flash("El nombre del proyecto es obligatorio.", "warning")
            return render_template(
                "projects/form.html",
                page_title=f"Editar: {project.name}",
                project=project,
                form_data=request.form,
                icon_catalog=PROJECT_ICON_CATALOG,
                is_edit=True,
            )

        slug = generate_slug(raw_slug if raw_slug else name)

        if not HEX_COLOR_RE.match(color):
            flash(
                "El color debe estar en formato hexadecimal válido (ej. #10B981).",
                "warning",
            )
            return render_template(
                "projects/form.html",
                page_title=f"Editar: {project.name}",
                project=project,
                form_data=request.form,
                icon_catalog=PROJECT_ICON_CATALOG,
                is_edit=True,
            )

        # Verificar unicidad del slug excluyendo el proyecto actual
        existing = Project.query.filter(
            Project.slug == slug, Project.id != project.id
        ).first()
        if existing:
            flash(
                f"El slug '{slug}' ya está en uso por otro emprendimiento.",
                "danger",
            )
            return render_template(
                "projects/form.html",
                page_title=f"Editar: {project.name}",
                project=project,
                form_data=request.form,
                icon_catalog=PROJECT_ICON_CATALOG,
                is_edit=True,
            )

        project.name = name
        project.slug = slug
        project.color = color
        project.icon = icon
        project.description = description
        db.session.commit()

        flash(f"Emprendimiento '{project.name}' actualizado correctamente.", "success")
        return redirect(url_for("projects.list_projects"))

    return render_template(
        "projects/form.html",
        page_title=f"Editar: {project.name}",
        project=project,
        form_data={},
        icon_catalog=PROJECT_ICON_CATALOG,
        is_edit=True,
    )


@projects_bp.route("/<int:project_id>/delete", methods=["POST"])
@login_required
def delete_project(project_id: int):
    """
    Elimina un proyecto aplicando la regla de seguridad contra borrado en cascada:
    Solo se permite eliminar un proyecto si NO tiene tareas asociadas.
    """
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
