"""
Script y comando CLI de inicialización de datos semilla (Seed) para Gestor Pepito.
Crea de forma idempotente:
1) Usuaria socia: Marcia Guzmán (marcia@gestorpepito.cl / marcia123 / tema: emprendedora)
2) Los 3 emprendimientos con sus slugs, colores e íconos oficiales.

Formas de ejecución:
    flask seed
    python -m app.seed
"""
import click
from flask import Flask
from app.extensions import db
from app.models import User, Project


# Datos semilla de los 3 emprendimientos de Marcia Guzmán
INITIAL_PROJECTS = [
    {
        "name": "El Rinconcito de Emiliano",
        "slug": "el-rinconcito-de-emiliano",
        "color": "#F59E0B",
        "icon": "UtensilsCrossed",
        "description": "Emprendimiento gastronómico y de repostería casera.",
    },
    {
        "name": "Tierra de Bichos",
        "slug": "tierra-de-bichos",
        "color": "#10B981",
        "icon": "Sprout",
        "description": "Emprendimiento enfocado en naturaleza, plantas y biodiversidad.",
    },
    {
        "name": "Gigantos Juegos",
        "slug": "gigantos-juegos",
        "color": "#6366F1",
        "icon": "PartyPopper",
        "description": "Arriendo y creación de juegos inflables y entretenimiento para eventos.",
    },
]


def run_seed() -> None:
    """
    Ejecuta la carga inicial de datos de manera idempotente.
    No duplica registros si el usuario o los proyectos ya existen en la base de datos.
    """
    # 1. Verificar o crear usuaria principal Marcia Guzmán
    marcia_email = "marcia@gestorpepito.cl"
    user = User.query.filter_by(email=marcia_email).first()

    if not user:
        user = User(
            email=marcia_email,
            full_name="Marcia Guzmán",
            theme="emprendedora",
        )
        # Hashear contraseña con Werkzeug a través del método del modelo User
        user.set_password("marcia123")
        db.session.add(user)
        db.session.flush()  # Obtener user.id antes de asociar proyectos
        click.echo(f"[SEED] Usuaria creada: {user.full_name} ({user.email})")
    else:
        click.echo(f"[SEED] Usuaria ya existe: {user.full_name} ({user.email})")

    # 2. Verificar o crear los 3 emprendimientos iniciales
    for proj_data in INITIAL_PROJECTS:
        project = Project.query.filter_by(slug=proj_data["slug"]).first()
        if not project:
            project = Project(
                name=proj_data["name"],
                slug=proj_data["slug"],
                color=proj_data["color"],
                icon=proj_data["icon"],
                description=proj_data["description"],
                user_id=user.id,
            )
            db.session.add(project)
            click.echo(
                f"[SEED] Proyecto creado: {project.name} ({project.color} | {project.icon})"
            )
        else:
            click.echo(f"[SEED] Proyecto ya existe: {project.name} ({project.slug})")

    db.session.commit()
    click.echo("[SEED] Proceso de seed finalizado correctamente.")


def register_seed_command(app: Flask) -> None:
    """Registra el comando CLI `flask seed` en la instancia de la aplicación."""

    @app.cli.command("seed")
    def seed_command():
        """Puebla la base de datos con la usuaria Marcia Guzmán y sus 3 emprendimientos."""
        run_seed()


if __name__ == "__main__":
    # Permite ejecutar directamente con: python -m app.seed
    from app import create_app

    flask_app = create_app()
    with flask_app.app_context():
        run_seed()

