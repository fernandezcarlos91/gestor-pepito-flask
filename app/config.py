"""
Configuración central de la aplicación Flask Gestor Pepito.
Carga variables desde el archivo .env y define parámetros de base de datos y servicios.
"""
import os
from dotenv import load_dotenv

# Cargar variables de entorno desde el archivo .env si existe
load_dotenv()


class Config:
    """Clase de configuración base para la aplicación."""

    # Clave secreta para proteger sesiones y formularios
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-key-gestor-pepito-2026")

    # URI de conexión a MySQL mediante PyMySQL
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL",
        "mysql+pymysql://root:password@localhost:3306/gestor_pepito_db",
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Temas visuales disponibles en la plataforma
    AVAILABLE_THEMES = ["default", "ocean", "forest", "sunset", "emprendedora"]

    # Configuración futura para la API de Google Gemini
    GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")
    GEMINI_MODEL = os.environ.get("GEMINI_MODEL", "gemini-1.5-flash")

    # Configuración futura para Google Calendar API
    GOOGLE_CLIENT_ID = os.environ.get("GOOGLE_CLIENT_ID", "")
    GOOGLE_CLIENT_SECRET = os.environ.get("GOOGLE_CLIENT_SECRET", "")
    GOOGLE_REDIRECT_URI = os.environ.get(
        "GOOGLE_REDIRECT_URI", "http://localhost:5000/calendar/oauth2callback"
    )
