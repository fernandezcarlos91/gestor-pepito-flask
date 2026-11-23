"""
Punto de entrada WSGI para servidores de aplicaciones en producción (Gunicorn / Render).
Expone la variable 'app' para el servidor WSGI.
"""
from app import create_app

app = create_app()

if __name__ == "__main__":
    app.run()
