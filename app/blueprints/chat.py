"""
Blueprint del Asistente Conversacional IA (chat).
Reservará las rutas para conversar con Gemini sobre organización de los emprendimientos.
"""
from flask import Blueprint, render_template
from flask_login import login_required

chat_bp = Blueprint("chat", __name__)


@chat_bp.route("/")
@login_required
def chat_home():
    """Vista base del asistente Pepito IA (la integración real se hará en fases posteriores)."""
    return render_template("base.html", page_title="Asistente Pepito IA")
