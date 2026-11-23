"""
Configuración central de la aplicación Flask Gestor Pepito.
Carga variables desde el archivo .env y construye la URI de conexión a MySQL:
mysql+pymysql://USUARIO:PASSWORD@HOST:PUERTO/gestor_pepito

Comandos de migración con Flask-Migrate:
    flask db init
    flask db migrate -m "inicial"
    flask db upgrade
"""
import os
from dotenv import load_dotenv

# Cargar variables de entorno desde el archivo .env si existe
load_dotenv()


def build_database_uri() -> str:
    """
    Obtiene la URI de base de datos desde DATABASE_URL o la construye
    a partir de MYSQL_USER, MYSQL_PASSWORD, MYSQL_HOST, MYSQL_PORT y MYSQL_DATABASE.
    Asegura el esquema 'mysql+pymysql://' para compatibilidad con PyMySQL en servicios nube.
    """
    database_url = os.environ.get("DATABASE_URL")
    if database_url:
        # Algunos proveedores de base de datos externa inyectan 'mysql://'
        # SQLAlchemy requiere 'mysql+pymysql://' para utilizar el driver PyMySQL
        if database_url.startswith("mysql://"):
            database_url = database_url.replace("mysql://", "mysql+pymysql://", 1)
        return database_url

    mysql_user = os.environ.get("MYSQL_USER", "USUARIO")
    mysql_password = os.environ.get("MYSQL_PASSWORD", "PASSWORD")
    mysql_host = os.environ.get("MYSQL_HOST", "localhost")
    mysql_port = os.environ.get("MYSQL_PORT", "3306")
    mysql_database = os.environ.get("MYSQL_DATABASE", "gestor_pepito")

    return (
        f"mysql+pymysql://{mysql_user}:{mysql_password}"
        f"@{mysql_host}:{mysql_port}/{mysql_database}"
    )


class Config:
    """Clase de configuración base para la aplicación."""

    # Clave secreta para proteger sesiones y mensajes flash
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-key-gestor-pepito")

    # URI de conexión a MySQL mediante PyMySQL
    SQLALCHEMY_DATABASE_URI = build_database_uri()
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Opciones del motor SQLAlchemy para reconexión y estabilidad en MySQL remoto (Render / Cloud)
    SQLALCHEMY_ENGINE_OPTIONS = {
        "pool_recycle": 280,
        "pool_pre_ping": True,
    }

    # Temas visuales disponibles en la plataforma
    AVAILABLE_THEMES = ["default", "ocean", "forest", "sunset", "emprendedora"]

    # Configuración para subida de avatares de usuario (máx. 2 MB)
    MAX_AVATAR_SIZE_BYTES = 2 * 1024 * 1024
    ALLOWED_AVATAR_EXTENSIONS = {"png", "jpg", "jpeg", "webp"}

    # Configuración principal para la API de Groq (Asistente Pepito IA)
    GROQ_API_KEY = os.environ.get("GROQ_API_KEY", "")
    GROQ_MODEL = (os.environ.get("GROQ_MODEL") or "openai/gpt-oss-20b").strip()

    # Configuración opcional/legado para la API de Google Gemini
    GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")
    GEMINI_MODEL = os.environ.get("GEMINI_MODEL", "gemini-1.5-flash")

    # Configuración para Google Calendar API
    GOOGLE_CLIENT_ID = os.environ.get("GOOGLE_CLIENT_ID", "")
    GOOGLE_CLIENT_SECRET = os.environ.get("GOOGLE_CLIENT_SECRET", "")
    GOOGLE_REDIRECT_URI = os.environ.get(
        "GOOGLE_REDIRECT_URI", "http://127.0.0.1:5001/calendar/oauth/callback"
    )
