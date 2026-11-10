"""
Blueprint de Proyectos / Emprendimientos (projects).
Permite gestionar El Rinconcito de Emiliano, Tierra de Bichos, Gigantos Juegos y nuevos proyectos.
"""
from flask import Blueprint, render_template

projects_bp = Blueprint("projects", __name__)


@projects_bp.route("/")
def list_projects():
    """Lista los emprendimientos registrados con sus colores e íconos."""
    return render_template("base.html", page_title="Mis Emprendimientos")
