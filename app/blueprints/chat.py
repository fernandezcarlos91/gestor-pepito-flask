"""
Blueprint del Asistente Conversacional IA (chat).
Reservará las rutas para conversar con Gemini sobre organización de los emprendimientos.
"""
from flask import Blueprint, render_template

chat_bp = Blueprint("chat", __name__)


@chat_bp.route("/")
def chat_home():
    """Vista base del asistente Pepito IA (la integración real se hará en fases posteriores)."""
    return render_template("base.html", page_title="Asistente Pepito IA")
