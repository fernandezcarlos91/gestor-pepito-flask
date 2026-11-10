"""
Blueprint de Calendario y Agenda (calendar_bp).
Gestionará la visualización de vencimientos y la sincronización con Google Calendar.
"""
from flask import Blueprint, render_template

calendar_bp = Blueprint("calendar", __name__)


@calendar_bp.route("/")
def calendar_view():
    """Vista base del calendario de actividades y entregas."""
    return render_template("base.html", page_title="Calendario y Agenda")
