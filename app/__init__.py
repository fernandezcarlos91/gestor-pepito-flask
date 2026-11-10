"""
Fábrica de aplicaciones (Application Factory) para Gestor Pepito.
Inicializa extensiones, modelos y registra los blueprints del sistema.
"""
from flask import Flask
from app.config import Config
from app.extensions import db, migrate, login_manager


def create_app(config_class=Config) -> Flask:
    """Crea y configura la instancia principal de la aplicación Flask."""
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Inicializar extensiones con la instancia de la aplicación
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)

    # Importar modelos para que Flask-Migrate los detecte correctamente
    from app import models  # noqa: F401

    # Importar y registrar blueprints
    from app.blueprints.auth import auth_bp
    from app.blueprints.dashboard import dashboard_bp
    from app.blueprints.projects import projects_bp
    from app.blueprints.tasks import tasks_bp
    from app.blueprints.chat import chat_bp
    from app.blueprints.calendar_bp import calendar_bp
    from app.blueprints.settings import settings_bp

    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(projects_bp, url_prefix="/projects")
    app.register_blueprint(tasks_bp, url_prefix="/tasks")
    app.register_blueprint(chat_bp, url_prefix="/chat")
    app.register_blueprint(calendar_bp, url_prefix="/calendar")
    app.register_blueprint(settings_bp, url_prefix="/settings")

    return app
