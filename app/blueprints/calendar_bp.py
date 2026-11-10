"""
Blueprint de Calendario y Agenda (calendar_bp).
Gestionará la visualización de vencimientos y la sincronización con Google Calendar.
"""
from flask import Blueprint, render_template
from flask_login import login_required

calendar_bp = Blueprint("calendar", __name__)


@calendar_bp.route("/")
@login_required
def calendar_view():
    """Vista base del calendario de actividades y entregas."""
    return render_template("base.html", page_title="Calendario y Agenda")
