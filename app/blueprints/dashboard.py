"""
Blueprint de Dashboard principal (dashboard).
Muestra las métricas generales y el resumen de los tres emprendimientos de Marcia.
"""
from flask import Blueprint, render_template

dashboard_bp = Blueprint("dashboard", __name__)


@dashboard_bp.route("/")
def index():
    """Vista principal del panel de control de Gestor Pepito."""
    return render_template("base.html", page_title="Dashboard General")
