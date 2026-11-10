"""
Instancias de extensiones Flask utilizadas en el proyecto.
Se inicializan sin aplicación para vincularse luego en la fábrica create_app().
"""
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager

# Instancia del ORM SQLAlchemy
db = SQLAlchemy()

# Instancia de gestión de migraciones con Alembic
migrate = Migrate()

# Instancia del gestor de sesiones y autenticación de usuarios
login_manager = LoginManager()
login_manager.login_view = "auth.login"
login_manager.login_message = "Por favor, inicia sesión para acceder a esta sección."
login_manager.login_message_category = "warning"
