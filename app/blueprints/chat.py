"""
Blueprint del Asistente Conversacional IA (chat).
Implementa la interfaz de mensajería con "Pepito IA" (impulsado por Groq),
el historial de conversaciones por usuario y la creación de tareas desde el chat.
"""
import re
from typing import Optional
from flask import (
    Blueprint,
    abort,
    flash,
    jsonify,
    redirect,
    render_template,
    request,
    url_for,
)
from flask_login import current_user, login_required
from app.extensions import db
from app.models import ChatConversation, ChatMessage, utc_now
from app.blueprints.projects import get_accessible_projects
from app.services.groq_service import GroqService, build_user_context

chat_bp = Blueprint("chat", __name__)

MAX_TITLE_LENGTH = 48
MAX_CUSTOM_TITLE_LENGTH = 120


def get_user_conversation_or_404(
    conversation_id: int, user_id: int
) -> ChatConversation:
    """Obtiene una conversación perteneciente al usuario autenticado o lanza 404."""
    conversation = ChatConversation.query.filter_by(
        id=conversation_id, user_id=user_id
    ).first()
    if not conversation:
        abort(404)
    return conversation


def generate_conversation_title(message_text: str) -> str:
    """
    Genera un título corto y legible a partir del primer mensaje del usuario
    en una conversación nueva (o devuelve 'Nueva conversación' si está vacío).
    """
    cleaned = re.sub(r"\s+", " ", (message_text or "").strip())
    if not cleaned:
        return "Nueva conversación"
    if len(cleaned) <= MAX_TITLE_LENGTH:
        return cleaned
    return cleaned[: MAX_TITLE_LENGTH - 3].rstrip() + "..."


@chat_bp.route("/", methods=["GET"])
@login_required
def chat_home():
    """
    Muestra la interfaz principal del Asistente Pepito IA con los mensajes
    de la conversación activa (o estado vacío con sugerencias iniciales).
    """
    conversation_id = request.args.get("conversation_id", type=int)

    conversations = (
        ChatConversation.query.filter_by(user_id=current_user.id)
        .order_by(ChatConversation.updated_at.desc(), ChatConversation.id.desc())
        .limit(20)
        .all()
    )

    active_conversation: Optional[ChatConversation] = None
    if conversation_id:
        active_conversation = ChatConversation.query.filter_by(
            id=conversation_id, user_id=current_user.id
        ).first()
    elif conversations:
        active_conversation = conversations[0]

    messages = (
        active_conversation.messages.order_by(
            ChatMessage.created_at.asc(), ChatMessage.id.asc()
        ).all()
        if active_conversation
        else []
    )

    projects = get_accessible_projects(current_user.id)
    groq_service = GroqService()

    return render_template(
        "chat/index.html",
        page_title="Asistente Pepito IA",
        conversations=conversations,
        active_conversation=active_conversation,
        messages=messages,
        projects=projects,
        is_ai_configured=groq_service.is_configured,
        ai_model=groq_service.model_name,
    )


@chat_bp.route("/new", methods=["POST"])
@login_required
def new_conversation():
    """
    Inicia una nueva conversación para el usuario actual.
    Si la conversación más reciente ya está vacía, la reutiliza para evitar duplicados vacíos.
    """
    latest = (
        ChatConversation.query.filter_by(user_id=current_user.id)
        .order_by(ChatConversation.updated_at.desc(), ChatConversation.id.desc())
        .first()
    )

    if latest and latest.messages.count() == 0 and latest.title == "Nueva conversación":
        conversation = latest
    else:
        conversation = ChatConversation(
            user_id=current_user.id,
            title="Nueva conversación",
        )
        db.session.add(conversation)
        db.session.commit()

    return redirect(url_for("chat.chat_home", conversation_id=conversation.id))


@chat_bp.route("/send", methods=["POST"])
@login_required
def send_message():
    """
    Recibe un mensaje del usuario, construye el contexto real de sus emprendimientos
    y tareas, consulta a Groq (Pepito IA), persiste ambos mensajes en la BD y
    ejecuta la creación de tareas cuando corresponda.
    """
    wants_json = (
        request.is_json
        or request.headers.get("X-Requested-With") == "XMLHttpRequest"
        or "application/json" in request.headers.get("Accept", "")
    )

    if request.is_json:
        payload = request.get_json(silent=True) or {}
        message_text = str(payload.get("message") or "").strip()
        raw_conv_id = payload.get("conversation_id")
        conversation_id = int(raw_conv_id) if str(raw_conv_id or "").isdigit() else None
    else:
        message_text = (request.form.get("message") or "").strip()
        conversation_id = request.form.get("conversation_id", type=int)

    if not message_text:
        if wants_json:
            return jsonify({"ok": False, "error": "Escribe un mensaje para consultar a Pepito IA."}), 400
        flash("Escribe un mensaje para consultar a Pepito IA.", "warning")
        return redirect(
            url_for("chat.chat_home", conversation_id=conversation_id)
            if conversation_id
            else url_for("chat.chat_home")
        )

    # Obtener la conversación activa o crear una nueva
    conversation: Optional[ChatConversation] = None
    if conversation_id:
        conversation = ChatConversation.query.filter_by(
            id=conversation_id, user_id=current_user.id
        ).first()
    else:
        latest_empty = (
            ChatConversation.query.filter_by(user_id=current_user.id)
            .order_by(ChatConversation.updated_at.desc(), ChatConversation.id.desc())
            .first()
        )
        if latest_empty and latest_empty.messages.count() == 0:
            conversation = latest_empty

    if conversation is None:
        conversation = ChatConversation(
            user_id=current_user.id,
            title=generate_conversation_title(message_text),
        )
        db.session.add(conversation)
        db.session.flush()
    else:
        # Si es el primer mensaje de una conversación nueva, asignar título corto
        existing_msg_count = conversation.messages.count()
        if existing_msg_count == 0 or conversation.title == "Nueva conversación":
            conversation.title = generate_conversation_title(message_text)

    # Construir contexto con datos reales antes de insertar el mensaje actual en el historial
    context = build_user_context(current_user, active_conversation=conversation)

    # Guardar mensaje del usuario
    user_msg = ChatMessage(
        conversation_id=conversation.id,
        sender="user",
        content=message_text,
    )
    db.session.add(user_msg)
    conversation.updated_at = utc_now()
    db.session.commit()

    # Consultar a Groq (incluye manejo seguro de errores y creación de tareas si aplica)
    groq_service = GroqService()
    reply_text = groq_service.generate_reply(message_text, context=context)

    # Guardar respuesta del asistente (o mensaje de error amigable)
    assistant_msg = ChatMessage(
        conversation_id=conversation.id,
        sender="assistant",
        content=reply_text,
    )
    db.session.add(assistant_msg)
    conversation.updated_at = utc_now()
    db.session.commit()

    if wants_json:
        return jsonify(
            {
                "ok": groq_service.last_error is None,
                "conversation_id": conversation.id,
                "conversation_title": conversation.title,
                "user_message": {
                    "id": user_msg.id,
                    "sender": user_msg.sender,
                    "content": user_msg.content,
                },
                "assistant_message": {
                    "id": assistant_msg.id,
                    "sender": assistant_msg.sender,
                    "content": assistant_msg.content,
                },
                "created_tasks": groq_service.last_created_tasks,
                "error_code": groq_service.last_error,
            }
        )

    if groq_service.last_error == "missing_api_key":
        flash(
            "Configura la variable GROQ_API_KEY en tu archivo .env para activar las respuestas de Pepito IA.",
            "warning",
        )
    elif groq_service.last_error:
        flash(
            "Pepito IA no pudo conectarse con Groq en este intento. Se registró el aviso en la conversación.",
            "warning",
        )
    elif groq_service.last_created_tasks:
        for created in groq_service.last_created_tasks:
            due_txt = f" (vence: {created['due_date']})" if created.get("due_date") else ""
            sync_txt = " [Sincronizada con Google Calendar]" if created.get("google_synced") else ""
            flash(
                f"Tarea '{created['title']}' creada en {created['project_name']}{due_txt}{sync_txt}.",
                "success",
            )

    return redirect(url_for("chat.chat_home", conversation_id=conversation.id))


@chat_bp.route("/<int:conversation_id>/rename", methods=["POST"])
@login_required
def rename_conversation(conversation_id: int):
    """
    Renombra una conversación existente validando que pertenezca al usuario actual
    y que el nuevo título no esté vacío (máximo 120 caracteres).
    """
    conversation = get_user_conversation_or_404(conversation_id, current_user.id)
    active_id = (
        request.form.get("active_conversation_id", type=int) or conversation.id
    )

    raw_title = request.form.get("title", "")
    new_title = re.sub(r"\s+", " ", raw_title.strip())

    if not new_title:
        flash("El título de la conversación no puede estar vacío.", "warning")
        return redirect(url_for("chat.chat_home", conversation_id=active_id))

    conversation.title = new_title[:MAX_CUSTOM_TITLE_LENGTH]
    conversation.updated_at = utc_now()
    db.session.commit()

    flash("Conversación renombrada correctamente.", "success")
    return redirect(url_for("chat.chat_home", conversation_id=active_id))


@chat_bp.route("/<int:conversation_id>/delete", methods=["POST"])
@login_required
def delete_conversation(conversation_id: int):
    """
    Elimina una conversación perteneciente al usuario autenticado junto con
    todos sus mensajes asociados. Si era la conversación activa, redirige a /chat/.
    """
    conversation = get_user_conversation_or_404(conversation_id, current_user.id)
    active_id = request.form.get("active_conversation_id", type=int)
    deleted_title = conversation.title

    # Borrar mensajes asociados y la conversación (respaldo explícito además del cascade del ORM)
    ChatMessage.query.filter_by(conversation_id=conversation.id).delete()
    db.session.delete(conversation)
    db.session.commit()

    flash(f"Conversación '{deleted_title}' eliminada.", "info")

    if active_id and active_id != conversation_id:
        still_exists = ChatConversation.query.filter_by(
            id=active_id, user_id=current_user.id
        ).first()
        if still_exists:
            return redirect(url_for("chat.chat_home", conversation_id=active_id))

    return redirect(url_for("chat.chat_home"))

