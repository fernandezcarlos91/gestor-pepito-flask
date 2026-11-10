"""
Blueprint de Ajustes y Personalización (settings).
Permite a la usuaria cambiar su avatar, nombre y elegir el tema visual de la aplicación.
"""
from flask import Blueprint, render_template
from flask_login import login_required

settings_bp = Blueprint("settings", __name__)


@settings_bp.route("/")
@login_required
def settings_view():
    """Vista base de configuración de perfil y temas (default, ocean, forest, sunset, emprendedora)."""
    return render_template("base.html", page_title="Ajustes y Personalización")
