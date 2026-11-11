"""
Blueprint de Ajustes y Personalización (settings).
Permite a la usuaria editar su perfil (nombre y correo con validación de unicidad),
cambiar su contraseña, seleccionar uno de los 5 temas visuales
(default, ocean, forest, sunset, emprendedora) y actualizar su avatar mediante
subida de archivo local (png, jpg, jpeg, webp hasta 2 MB) o quitarlo.
"""
import os
import re
import uuid
from typing import Optional, List, Dict, Set
from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    current_app,
)
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
from app.extensions import db
from app.models import User

settings_bp = Blueprint("settings", __name__)

# Extensiones permitidas y límite de tamaño (2 MB) para el avatar
ALLOWED_EXTENSIONS: Set[str] = {"png", "jpg", "jpeg", "webp"}
MAX_AVATAR_BYTES: int = 2 * 1024 * 1024

# Validación básica de formato de correo electrónico
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

# Catálogo visual de los 5 temas disponibles en Gestor Pepito
THEME_CATALOG: List[Dict[str, str]] = [
    {
        "id": "default",
        "name": "Corporativo (Default)",
        "description": "Azul índigo profesional y barra lateral oscura clásica.",
        "sidebar_bg": "#111827",
        "accent": "#6366F1",
        "main_bg": "#F3F4F6",
        "icon": "bi-stars",
    },
    {
        "id": "ocean",
        "name": "Océano (Ocean)",
        "description": "Tonos azul marino profundo y cian refrescante.",
        "sidebar_bg": "#0B192C",
        "accent": "#0284C7",
        "main_bg": "#F0F9FF",
        "icon": "bi-water",
    },
    {
        "id": "forest",
        "name": "Bosque (Forest)",
        "description": "Tonos verde bosque y esmeralda inspirados en la naturaleza.",
        "sidebar_bg": "#06281E",
        "accent": "#059669",
        "main_bg": "#ECFDF5",
        "icon": "bi-tree-fill",
    },
    {
        "id": "sunset",
        "name": "Atardecer (Sunset)",
        "description": "Tonos cálidos terracota, ámbar y coral acogedor.",
        "sidebar_bg": "#2A120A",
        "accent": "#EA580C",
        "main_bg": "#FFF7ED",
        "icon": "bi-brightness-alt-high-fill",
    },
    {
        "id": "emprendedora",
        "name": "Emprendedora",
        "description": "Paleta violeta y magenta vibrante pensada para energía creativa.",
        "sidebar_bg": "#240B4C",
        "accent": "#DB2777",
        "main_bg": "#FDF4FF",
        "icon": "bi-rocket-takeoff-fill",
    },
]

VALID_THEME_IDS: Set[str] = {item["id"] for item in THEME_CATALOG}


def get_file_extension(filename: Optional[str]) -> str:
    """Extrae la extensión en minúsculas de un nombre de archivo o cadena vacía si no tiene."""
    if not filename or "." not in filename:
        return ""
    return filename.rsplit(".", 1)[1].lower().strip()


def get_avatars_upload_folder() -> str:
    """Devuelve la ruta absoluta hacia app/static/uploads/avatars y garantiza su existencia."""
    folder = os.path.join(current_app.root_path, "static", "uploads", "avatars")
    os.makedirs(folder, exist_ok=True)
    return folder


def delete_old_local_avatar(avatar_url: Optional[str]) -> None:
    """Elimina del disco el archivo de avatar local anterior si pertenecía a static/uploads/avatars/."""
    if not avatar_url:
        return
    prefix = "/static/uploads/avatars/"
    if avatar_url.startswith(prefix):
        old_filename = os.path.basename(avatar_url[len(prefix) :])
        if old_filename and old_filename != ".gitkeep":
            old_path = os.path.join(get_avatars_upload_folder(), old_filename)
            if os.path.isfile(old_path):
                try:
                    os.remove(old_path)
                except OSError:
                    pass


@settings_bp.route("/", methods=["GET"])
@login_required
def settings_view():
    """Vista principal de Ajustes y Personalización (perfil, contraseña, tema y avatar)."""
    return render_template(
        "settings/index.html",
        page_title="Ajustes y Personalización",
        themes=THEME_CATALOG,
    )


@settings_bp.route("/profile", methods=["POST"])
@login_required
def update_profile():
    """Actualiza el nombre completo y correo electrónico del usuario validando unicidad."""
    full_name = request.form.get("full_name", "").strip()
    email = request.form.get("email", "").strip().lower()

    if not full_name:
        flash("El nombre completo no puede estar vacío.", "warning")
        return redirect(url_for("settings.settings_view"))

    if len(full_name) > 120:
        flash("El nombre completo no puede superar los 120 caracteres.", "warning")
        return redirect(url_for("settings.settings_view"))

    if not email or not EMAIL_RE.match(email):
        flash("Por favor, ingresa un correo electrónico válido.", "warning")
        return redirect(url_for("settings.settings_view"))

    # Validar que ningún otro usuario tenga registrado el mismo email
    existing_user = User.query.filter(
        User.email == email,
        User.id != current_user.id,
    ).first()
    if existing_user:
        flash(
            "Ese correo electrónico ya está siendo utilizado por otra cuenta.",
            "danger",
        )
        return redirect(url_for("settings.settings_view"))

    current_user.full_name = full_name
    current_user.email = email
    db.session.commit()

    flash("Datos de tu perfil actualizados correctamente.", "success")
    return redirect(url_for("settings.settings_view"))


@settings_bp.route("/password", methods=["POST"])
@login_required
def update_password():
    """Cambia la contraseña validando la contraseña actual y coincidencia de la nueva."""
    current_password = request.form.get("current_password", "")
    new_password = request.form.get("new_password", "")
    confirm_password = request.form.get("confirm_password", "")

    if not current_password or not new_password or not confirm_password:
        flash(
            "Completa la contraseña actual, la nueva contraseña y su confirmación.",
            "warning",
        )
        return redirect(url_for("settings.settings_view"))

    if not current_user.check_password(current_password):
        flash("La contraseña actual ingresada es incorrecta.", "danger")
        return redirect(url_for("settings.settings_view"))

    if len(new_password) < 6:
        flash("La nueva contraseña debe tener al menos 6 caracteres.", "warning")
        return redirect(url_for("settings.settings_view"))

    if new_password != confirm_password:
        flash("La nueva contraseña y su confirmación no coinciden.", "danger")
        return redirect(url_for("settings.settings_view"))

    current_user.set_password(new_password)
    db.session.commit()

    flash("Tu contraseña ha sido actualizada exitosamente.", "success")
    return redirect(url_for("settings.settings_view"))


@settings_bp.route("/theme", methods=["POST"])
@login_required
def update_theme():
    """Guarda el tema visual seleccionado por el usuario."""
    selected_theme = request.form.get("theme", "").strip().lower()

    if selected_theme not in VALID_THEME_IDS:
        flash("El tema seleccionado no es válido.", "danger")
        return redirect(url_for("settings.settings_view"))

    current_user.theme = selected_theme
    db.session.commit()

    theme_label = next(
        (t["name"] for t in THEME_CATALOG if t["id"] == selected_theme),
        selected_theme,
    )
    flash(f"Tema visual cambiado a '{theme_label}'.", "success")
    return redirect(url_for("settings.settings_view"))


@settings_bp.route("/avatar", methods=["POST"])
@login_required
def update_avatar():
    """
    Actualiza el avatar del usuario mediante subida de archivo local
    en app/static/uploads/avatars/ (png, jpg, jpeg, webp, máx. 2 MB),
    o permite quitarlo para restablecer las iniciales.
    """
    action = request.form.get("action", "upload").strip()

    # Opción para eliminar el avatar actual y volver a mostrar iniciales
    if action == "remove":
        delete_old_local_avatar(current_user.avatar_url)
        current_user.avatar_url = None
        db.session.commit()
        flash("Avatar eliminado. Ahora se mostrarán tus iniciales.", "info")
        return redirect(url_for("settings.settings_view"))

    uploaded_file = request.files.get("avatar_file")

    # Subida de archivo local
    if uploaded_file and uploaded_file.filename:
        ext = get_file_extension(uploaded_file.filename)
        if ext not in ALLOWED_EXTENSIONS:
            flash(
                "Formato de imagen no válido. Solo se permiten archivos PNG, JPG, JPEG o WEBP.",
                "danger",
            )
            return redirect(url_for("settings.settings_view"))

        # Medir tamaño del archivo de forma segura
        uploaded_file.stream.seek(0, os.SEEK_END)
        file_size = uploaded_file.stream.tell()
        uploaded_file.stream.seek(0)

        if file_size <= 0:
            flash("El archivo seleccionado está vacío.", "warning")
            return redirect(url_for("settings.settings_view"))

        max_bytes = current_app.config.get("MAX_AVATAR_SIZE_BYTES", MAX_AVATAR_BYTES)
        if file_size > max_bytes:
            flash(
                "La imagen supera el tamaño máximo permitido de 2 MB.",
                "danger",
            )
            return redirect(url_for("settings.settings_view"))

        upload_folder = get_avatars_upload_folder()
        safe_ext = secure_filename(ext) or ext
        unique_name = f"avatar_u{current_user.id}_{uuid.uuid4().hex[:10]}.{safe_ext}"
        destination_path = os.path.join(upload_folder, unique_name)

        try:
            uploaded_file.save(destination_path)
        except OSError:
            flash(
                "No fue posible guardar el archivo en el servidor. Inténtalo nuevamente.",
                "danger",
            )
            return redirect(url_for("settings.settings_view"))

        # Limpiar avatar local anterior si existía
        delete_old_local_avatar(current_user.avatar_url)

        # Guardar ruta relativa accesible desde el navegador
        current_user.avatar_url = f"/static/uploads/avatars/{unique_name}"
        db.session.commit()

        flash("Tu foto de perfil se ha subido y actualizado correctamente.", "success")
        return redirect(url_for("settings.settings_view"))

    flash(
        "Selecciona un archivo de imagen (PNG, JPG, JPEG o WEBP) para actualizar tu avatar.",
        "warning",
    )
    return redirect(url_for("settings.settings_view"))
