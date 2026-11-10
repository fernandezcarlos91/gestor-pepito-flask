"""
Blueprint de Autenticación (auth).
Gestiona inicio de sesión (/auth/login), cierre de sesión (/auth/logout)
y registro básico (/auth/register) utilizando Flask-Login y Werkzeug.
"""
from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from app.extensions import db
from app.models import User

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    """
    Ruta para iniciar sesión.
    Si el usuario ya está autenticado, redirige directamente al dashboard.
    """
    if current_user.is_authenticated:
        return redirect(url_for("dashboard.index"))

    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        remember = request.form.get("remember") == "on"

        # Validación mínima de campos obligatorios
        if not email or not password:
            flash("Por favor, ingresa tu correo electrónico y contraseña.", "warning")
            return render_template("auth/login.html", email=email)

        user = User.query.filter_by(email=email).first()
        if user and user.check_password(password):
            login_user(user, remember=remember)
            flash(f"¡Bienvenida de vuelta, {user.full_name}!", "success")
            next_page = request.args.get("next")
            if next_page and next_page.startswith("/"):
                return redirect(next_page)
            return redirect(url_for("dashboard.index"))

        flash("Correo electrónico o contraseña incorrectos.", "danger")
        return render_template("auth/login.html", email=email)

    return render_template("auth/login.html")


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    """
    Ruta de registro simple de usuario.
    Para la demostración principal se recomienda utilizar el usuario creado con `flask seed`.
    """
    if current_user.is_authenticated:
        return redirect(url_for("dashboard.index"))

    if request.method == "POST":
        full_name = request.form.get("full_name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        if not full_name or not email or not password:
            flash("Todos los campos son obligatorios para registrarse.", "warning")
            return render_template(
                "auth/register.html", full_name=full_name, email=email
            )

        if len(password) < 6:
            flash("La contraseña debe tener al menos 6 caracteres.", "warning")
            return render_template(
                "auth/register.html", full_name=full_name, email=email
            )

        existing_user = User.query.filter_by(email=email).first()
        if existing_user:
            flash("Ya existe una cuenta registrada con ese correo electrónico.", "danger")
            return render_template(
                "auth/register.html", full_name=full_name, email=email
            )

        new_user = User(
            full_name=full_name,
            email=email,
            theme="emprendedora",
        )
        new_user.set_password(password)
        db.session.add(new_user)
        db.session.commit()

        login_user(new_user)
        flash(f"Cuenta creada exitosamente. ¡Hola, {new_user.full_name}!", "success")
        return redirect(url_for("dashboard.index"))

    return render_template("auth/register.html")


@auth_bp.route("/logout")
@login_required
def logout():
    """Cierra la sesión activa del usuario y redirige a la pantalla de login."""
    logout_user()
    flash("Has cerrado sesión correctamente.", "info")
    return redirect(url_for("auth.login"))
