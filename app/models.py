"""
Modelos de base de datos para Gestor Pepito.
Incluye Usuarios, Proyectos (Emprendimientos), Tareas, Subtareas y Conversaciones de Chat.
"""
from datetime import datetime, timezone
from typing import List
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from sqlalchemy.dialects import mysql
from app.extensions import db, login_manager


def utc_now():
    """Devuelve la fecha y hora actual en UTC."""
    return datetime.now(timezone.utc)


class User(UserMixin, db.Model):
    """Modelo que representa a un usuario del sistema (ej. Marcia Guzmán)."""

    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    full_name = db.Column(db.String(120), nullable=False)
    # avatar_url almacena Data URI Base64 (data:image/<tipo>;base64,...) para persistencia en Render
    # o URL/ruta relativa previa. En MySQL usa LONGTEXT (hasta 4 GB) para soportar imágenes de 2 MB.
    avatar_url = db.Column(
        db.Text().with_variant(mysql.LONGTEXT, "mysql"),
        nullable=True,
    )
    theme = db.Column(db.String(50), nullable=False, default="default")
    google_refresh_token = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, nullable=False, default=utc_now)
    updated_at = db.Column(
        db.DateTime, nullable=False, default=utc_now, onupdate=utc_now
    )

    # Relaciones con otros modelos
    projects = db.relationship("Project", backref="owner", lazy="dynamic")
    tasks = db.relationship(
        "Task", backref="user", lazy="dynamic", cascade="all, delete-orphan"
    )
    conversations = db.relationship(
        "ChatConversation",
        backref="user",
        lazy="dynamic",
        cascade="all, delete-orphan",
    )

    def set_password(self, password: str) -> None:
        """Genera y almacena el hash seguro de la contraseña."""
        self.password_hash = generate_password_hash(password, method="pbkdf2:sha256")

    def check_password(self, password: str) -> bool:
        """Verifica si la contraseña ingresada coincide con el hash almacenado."""
        return check_password_hash(self.password_hash, password)

    def __repr__(self) -> str:
        return f"<User {self.email}>"


@login_manager.user_loader
def load_user(user_id: str):
    """Callback requerido por Flask-Login para cargar al usuario de la sesión activa."""
    return db.session.get(User, int(user_id))


class Project(db.Model):
    """
    Modelo que representa un emprendimiento o proyecto.
    Semilla inicial prevista:
    - El Rinconcito de Emiliano (#F59E0B)
    - Tierra de Bichos (#10B981)
    - Gigantos Juegos (#6366F1)
    """

    __tablename__ = "projects"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    slug = db.Column(db.String(120), unique=True, nullable=False, index=True)
    color = db.Column(db.String(7), nullable=False, default="#6366F1")
    icon = db.Column(db.String(50), nullable=False, default="bi-briefcase")
    description = db.Column(db.Text, nullable=True)
    # FK opcional para permitir proyectos globales o asignados a un usuario específico
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)
    created_at = db.Column(db.DateTime, nullable=False, default=utc_now)
    updated_at = db.Column(
        db.DateTime, nullable=False, default=utc_now, onupdate=utc_now
    )

    # Relación con las tareas del emprendimiento
    tasks = db.relationship(
        "Task", backref="project", lazy="dynamic", cascade="all, delete-orphan"
    )

    def __repr__(self) -> str:
        return f"<Project {self.name} ({self.color})>"


class Task(db.Model):
    """
    Modelo que representa una tarea asociada a un emprendimiento y a un usuario.
    Prioridades válidas: baja | media | alta | urgente
    Estados válidos: pendiente | en_progreso | completada
    """

    __tablename__ = "tasks"

    PRIORITIES = ("baja", "media", "alta", "urgente")
    STATUSES = ("pendiente", "en_progreso", "completada")

    id = db.Column(db.Integer, primary_key=True)
    project_id = db.Column(db.Integer, db.ForeignKey("projects.id"), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=True)
    priority = db.Column(db.String(20), nullable=False, default="media")
    status = db.Column(db.String(20), nullable=False, default="pendiente")
    due_date = db.Column(db.DateTime, nullable=True)
    google_event_id = db.Column(db.String(255), nullable=True)
    sync_pending = db.Column(db.Boolean, nullable=False, default=False)
    created_at = db.Column(db.DateTime, nullable=False, default=utc_now)
    updated_at = db.Column(
        db.DateTime, nullable=False, default=utc_now, onupdate=utc_now
    )

    # Relación con las subtareas ordenadas por sort_order
    subtasks = db.relationship(
        "Subtask",
        backref="task",
        lazy="dynamic",
        cascade="all, delete-orphan",
        order_by="Subtask.sort_order.asc()",
    )

    @property
    def ordered_subtasks(self) -> List["Subtask"]:
        """Devuelve la lista de subtareas ordenadas por sort_order ascendente."""
        return self.subtasks.order_by(Subtask.sort_order.asc(), Subtask.id.asc()).all()

    @property
    def subtasks_total(self) -> int:
        """Devuelve el total de subtareas asociadas a esta tarea."""
        return self.subtasks.count()

    @property
    def subtasks_completed(self) -> int:
        """Devuelve la cantidad de subtareas completadas de esta tarea."""
        return self.subtasks.filter_by(is_completed=True).count()

    @property
    def subtasks_progress_percent(self) -> int:
        """Calcula el porcentaje de avance de las subtareas (0 a 100)."""
        total = self.subtasks_total
        if total == 0:
            return 0
        return int(round((self.subtasks_completed / total) * 100))

    def __repr__(self) -> str:
        return f"<Task {self.title} [{self.status}]>"


class Subtask(db.Model):
    """Modelo que representa un paso o subtarea dentro de una tarea principal."""

    __tablename__ = "subtasks"

    id = db.Column(db.Integer, primary_key=True)
    task_id = db.Column(db.Integer, db.ForeignKey("tasks.id"), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    is_completed = db.Column(db.Boolean, nullable=False, default=False)
    sort_order = db.Column(db.Integer, nullable=False, default=0)
    created_at = db.Column(db.DateTime, nullable=False, default=utc_now)
    updated_at = db.Column(
        db.DateTime, nullable=False, default=utc_now, onupdate=utc_now
    )

    def __repr__(self) -> str:
        return f"<Subtask {self.title} (Completada={self.is_completed})>"


class ChatConversation(db.Model):
    """Modelo que agrupa un hilo de conversación con el asistente IA."""

    __tablename__ = "chat_conversations"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    title = db.Column(db.String(200), nullable=False, default="Nueva conversación")
    created_at = db.Column(db.DateTime, nullable=False, default=utc_now)
    updated_at = db.Column(
        db.DateTime, nullable=False, default=utc_now, onupdate=utc_now
    )

    # Mensajes pertenecientes a esta conversación ordenados cronológicamente
    messages = db.relationship(
        "ChatMessage",
        backref="conversation",
        lazy="dynamic",
        cascade="all, delete-orphan",
        order_by="ChatMessage.created_at.asc()",
    )

    def __repr__(self) -> str:
        return f"<ChatConversation {self.id} - {self.title}>"


class ChatMessage(db.Model):
    """
    Modelo que almacena cada mensaje individual dentro de una conversación.
    Emisores válidos (sender): user | assistant | system
    """

    __tablename__ = "chat_messages"

    SENDERS = ("user", "assistant", "system")

    id = db.Column(db.Integer, primary_key=True)
    conversation_id = db.Column(
        db.Integer, db.ForeignKey("chat_conversations.id"), nullable=False
    )
    sender = db.Column(db.String(20), nullable=False, default="user")
    content = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, nullable=False, default=utc_now)

    def __repr__(self) -> str:
        return f"<ChatMessage {self.sender} en conv={self.conversation_id}>"
