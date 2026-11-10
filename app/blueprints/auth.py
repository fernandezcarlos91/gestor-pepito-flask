"""
Blueprint de Autenticación (auth).
Gestionará el inicio de sesión, cierre de sesión y protección de cuenta.
"""
from flask import Blueprint, render_template

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    """Ruta base para inicio de sesión (se completará en la Fase 2)."""
    return render_template("base.html", page_title="Iniciar Sesión")


@auth_bp.route("/logout")
def logout():
    """Ruta base para cerrar la sesión activa."""
    return render_template("base.html", page_title="Sesión Cerrada")
