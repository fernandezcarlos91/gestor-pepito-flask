"""
Configuración central de la aplicación Flask Gestor Pepito.
Carga variables desde el archivo .env y construye la URI de conexión a MySQL:
mysql+pymysql://USUARIO:PASSWORD@HOST:PUERTO/gestor_pepito

Soporta conexiones estándar locales (MySQL/Docker) y remotas con TLS/SSL (TiDB Cloud Serverless).

Comandos de migración con Flask-Migrate:
    flask db init
    flask db migrate -m "inicial"
    flask db upgrade
"""
import os
import ssl
from typing import Dict, Any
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


def build_engine_options() -> Dict[str, Any]:
    """
    Construye las opciones del motor SQLAlchemy.
    - Configura pool_recycle y pool_pre_ping para estabilidad en conexiones remotas.
    - Detecta si la conexión apunta a TiDB Cloud Serverless o exige TLS/SSL y configura
      el contexto SSL estándar en connect_args['ssl'] para PyMySQL, sin romper entornos locales.
    """
    options: Dict[str, Any] = {
        "pool_recycle": 280,
        "pool_pre_ping": True,
    }

    raw_url = (os.environ.get("DATABASE_URL") or "").lower()
    raw_host = (os.environ.get("MYSQL_HOST") or "").lower()
    ssl_ca = os.environ.get("MYSQL_SSL_CA") or os.environ.get("TIDB_SSL_CA")
    use_ssl_env = os.environ.get("MYSQL_USE_SSL", "").lower() in ("1", "true", "yes")

    # Detectar si apunta a TiDB Cloud Serverless o requiere SSL explícito
    is_tidb = "tidbcloud.com" in raw_url or "tidbcloud.com" in raw_host
    requires_ssl = is_tidb or use_ssl_env or bool(ssl_ca) or ("ssl" in raw_url)

    if requires_ssl:
        connect_args: Dict[str, Any] = {}
        if ssl_ca and os.path.exists(ssl_ca):
            connect_args["ssl"] = {"ca": ssl_ca}
        else:
            # En Linux / Render y entornos modernos, el contexto por defecto carga
            # los certificados CA de confianza del sistema operativo para verificar el endpoint TLS
            connect_args["ssl"] = ssl.create_default_context()
        options["connect_args"] = connect_args

    return options


class Config:
    """Clase de configuración base para la aplicación."""

    # Clave secreta para proteger sesiones y mensajes flash
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-key-gestor-pepito")

    # URI de conexión a MySQL mediante PyMySQL
    SQLALCHEMY_DATABASE_URI = build_database_uri()
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Opciones del motor SQLAlchemy para reconexión y compatibilidad TLS/SSL (TiDB Cloud / Render)
    SQLALCHEMY_ENGINE_OPTIONS = build_engine_options()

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
