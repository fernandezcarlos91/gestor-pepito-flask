"""avatar_data_url

Revision ID: 0002_avatar_data_url
Revises: 0001_inicial
Create Date: 2026-11-24 18:30:00.000000

Permite almacenar imágenes de avatar en formato Base64 (data URI)
directamente en la base de datos cambiando el tipo de columna avatar_url
en la tabla users de VARCHAR(255) a Text / LONGTEXT para evitar pérdida en
servidores efímeros (como Render).
"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import mysql


# Identificadores de revisión utilizados por Alembic.
revision = "0002_avatar_data_url"
down_revision = "0001_inicial"
branch_labels = None
depends_on = None


def upgrade():
    """Modifica la columna avatar_url de users a Text/LONGTEXT para soportar Data URI Base64 de hasta 2 MB."""
    with op.batch_alter_table("users", schema=None) as batch_op:
        batch_op.alter_column(
            "avatar_url",
            existing_type=sa.String(length=255),
            type_=sa.Text().with_variant(mysql.LONGTEXT, "mysql"),
            existing_nullable=True,
        )


def downgrade():
    """Revierte la columna avatar_url a String(255)."""
    with op.batch_alter_table("users", schema=None) as batch_op:
        batch_op.alter_column(
            "avatar_url",
            existing_type=sa.Text().with_variant(mysql.LONGTEXT, "mysql"),
            type_=sa.String(length=255),
            existing_nullable=True,
        )
