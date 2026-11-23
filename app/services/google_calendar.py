"""
Servicio de integración y sincronización con Google Calendar API (Fase 6).
Permite gestionar la autorización OAuth2 (consentimiento y canje de refresh_token),
la construcción del cliente autenticado y la sincronización (creación/actualización)
de eventos en el calendario principal para tareas con fecha de vencimiento (due_date).
"""
import os
import logging
from datetime import datetime, timedelta
from typing import Optional, Tuple, Dict, Any, List

# Permitir HTTP para desarrollo local (evita InsecureTransportError de oauthlib)
os.environ.setdefault("OAUTHLIB_INSECURE_TRANSPORT", "1")

from flask import current_app
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import Flow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

logger = logging.getLogger(__name__)

# Alcances mínimos requeridos: gestionar eventos en los calendarios del usuario
SCOPES: List[str] = ["https://www.googleapis.com/auth/calendar.events"]


class GoogleCalendarService:
    """Clase encargada de autenticar y sincronizar tareas con Google Calendar."""

    def __init__(self, refresh_token: Optional[str] = None):
        """Inicializa el servicio con el refresh_token del usuario si ya está vinculado."""
        self.refresh_token = refresh_token

    @staticmethod
    def is_configured() -> bool:
        """
        Verifica si las credenciales de OAuth2 (CLIENT_ID y CLIENT_SECRET)
        están configuradas en la aplicación.
        """
        client_id = current_app.config.get("GOOGLE_CLIENT_ID", "").strip()
        client_secret = current_app.config.get("GOOGLE_CLIENT_SECRET", "").strip()
        return bool(client_id and client_secret)

    @staticmethod
    def get_client_config() -> Dict[str, Any]:
        """Construye el diccionario de configuración del cliente web para google-auth-oauthlib."""
        client_id = current_app.config.get("GOOGLE_CLIENT_ID", "").strip()
        client_secret = current_app.config.get("GOOGLE_CLIENT_SECRET", "").strip()
        redirect_uri = current_app.config.get(
            "GOOGLE_REDIRECT_URI",
            "http://127.0.0.1:5001/calendar/oauth/callback",
        ).strip()

        return {
            "web": {
                "client_id": client_id,
                "client_secret": client_secret,
                "auth_uri": "https://accounts.google.com/o/oauth2/auth",
                "token_uri": "https://oauth2.googleapis.com/token",
                "redirect_uris": [redirect_uri],
            }
        }

    @classmethod
    def get_authorization_url(cls, state: Optional[str] = None) -> Tuple[str, str]:
        """
        Genera la URL de autorización hacia el servidor OAuth2 de Google.
        Fuerza prompt='consent' y access_type='offline' para garantizar la entrega del refresh_token.
        Retorna (authorization_url, state).
        """
        if not cls.is_configured():
            raise ValueError(
                "Google Calendar no está configurado. Faltan GOOGLE_CLIENT_ID o GOOGLE_CLIENT_SECRET."
            )

        client_config = cls.get_client_config()
        redirect_uri = client_config["web"]["redirect_uris"][0]

        flow = Flow.from_client_config(
            client_config,
            scopes=SCOPES,
            redirect_uri=redirect_uri,
            state=state,
        )

        auth_url, generated_state = flow.authorization_url(
            access_type="offline",
            include_granted_scopes="true",
            prompt="consent",
        )
        return auth_url, generated_state

    @classmethod
    def exchange_code_for_token(cls, code: str, state: Optional[str] = None) -> Optional[str]:
        """
        Canjea el código de autorización devuelto por Google por las credenciales OAuth2.
        Devuelve el refresh_token si fue obtenido exitosamente.
        """
        if not cls.is_configured():
            logger.error("Intento de intercambio de token con Google Calendar no configurado.")
            return None

        client_config = cls.get_client_config()
        redirect_uri = client_config["web"]["redirect_uris"][0]

        flow = Flow.from_client_config(
            client_config,
            scopes=SCOPES,
            redirect_uri=redirect_uri,
            state=state,
        )

        try:
            flow.fetch_token(code=code)
            credentials = flow.credentials
            return credentials.refresh_token
        except Exception as exc:
            logger.error("Error al canjear código de autorización con Google: %s", exc)
            return None

    def _build_service(self):
        """Construye y devuelve el cliente Resource de Google Calendar API."""
        if not self.refresh_token:
            return None

        client_id = current_app.config.get("GOOGLE_CLIENT_ID", "").strip()
        client_secret = current_app.config.get("GOOGLE_CLIENT_SECRET", "").strip()

        if not client_id or not client_secret:
            return None

        try:
            credentials = Credentials(
                None,
                refresh_token=self.refresh_token,
                token_uri="https://oauth2.googleapis.com/token",
                client_id=client_id,
                client_secret=client_secret,
                scopes=SCOPES,
            )
            return build("calendar", "v3", credentials=credentials, cache_discovery=False)
        except Exception as exc:
            logger.error("Error al instanciar el cliente de Google Calendar: %s", exc)
            return None

    def _build_event_body(self, task) -> Dict[str, Any]:
        """Construye la estructura de datos requerida por la API de Google Calendar para un evento."""
        project_name = task.project.name if task.project else "Sin Proyecto"
        summary = f"[{project_name}] {task.title}"

        # Preparar descripción detallada con estado, prioridad y subtareas
        desc_lines = [
            f"Emprendimiento: {project_name}",
            f"Prioridad: {task.priority.capitalize()}",
            f"Estado: {task.status.capitalize()}",
        ]
        if task.description:
            desc_lines.append("")
            desc_lines.append(task.description)

        # Si tiene subtareas, agregarlas como lista
        if hasattr(task, "ordered_subtasks"):
            subtasks = task.ordered_subtasks
            if subtasks:
                desc_lines.append("")
                desc_lines.append("Subtareas:")
                for sub in subtasks:
                    mark = "[x]" if sub.is_completed else "[ ]"
                    desc_lines.append(f"{mark} {sub.title}")

        description = "\n".join(desc_lines)

        due_dt: datetime = task.due_date

        # Si la hora y minutos son 00:00, registrar como evento de día completo
        if due_dt.hour == 0 and due_dt.minute == 0:
            date_str = due_dt.strftime("%Y-%m-%d")
            start = {"date": date_str}
            end = {"date": date_str}
        else:
            # Evento con hora definida: duración predeterminada de 1 hora
            start_iso = due_dt.isoformat()
            end_dt = due_dt + timedelta(hours=1)
            end_iso = end_dt.isoformat()
            start = {"dateTime": start_iso, "timeZone": "America/Santiago"}
            end = {"dateTime": end_iso, "timeZone": "America/Santiago"}

        return {
            "summary": summary,
            "description": description,
            "start": start,
            "end": end,
        }

    def sync_task_event(self, task) -> Optional[str]:
        """
        Crea o actualiza el evento en el calendario principal de Google Calendar.
        Si la tarea ya posee google_event_id, intenta actualizarlo. Si fue eliminado (404),
        lo crea de nuevo. Retorna el ID del evento en Google Calendar o None ante error.
        """
        if not task or not task.due_date:
            return None

        service = self._build_service()
        if not service:
            logger.warning("No se pudo iniciar servicio de Google Calendar (sin token o credenciales).")
            return None

        event_body = self._build_event_body(task)

        # Caso 1: Actualizar evento existente
        if task.google_event_id:
            try:
                updated_event = (
                    service.events()
                    .update(
                        calendarId="primary",
                        eventId=task.google_event_id,
                        body=event_body,
                    )
                    .execute()
                )
                logger.info(
                    "Evento '%s' actualizado en Google Calendar (ID: %s)",
                    task.title,
                    updated_event.get("id"),
                )
                return updated_event.get("id")
            except HttpError as http_err:
                if http_err.resp.status == 404:
                    logger.info(
                        "Evento %s no existe en Google Calendar (404). Se creará uno nuevo.",
                        task.google_event_id,
                    )
                else:
                    logger.error(
                        "Error HTTP al actualizar evento en Google Calendar: %s", http_err
                    )
                    return None
            except Exception as exc:
                logger.error("Error al actualizar evento en Google Calendar: %s", exc)
                return None

        # Caso 2: Crear nuevo evento en Google Calendar
        try:
            created_event = (
                service.events()
                .insert(calendarId="primary", body=event_body)
                .execute()
            )
            event_id = created_event.get("id")
            logger.info(
                "Evento '%s' creado en Google Calendar con ID: %s",
                task.title,
                event_id,
            )
            return event_id
        except Exception as exc:
            logger.error("Error al crear evento en Google Calendar: %s", exc)
            return None

    def delete_task_event(self, google_event_id: str) -> bool:
        """Elimina un evento de Google Calendar dado su ID."""
        if not google_event_id:
            return False

        service = self._build_service()
        if not service:
            return False

        try:
            service.events().delete(calendarId="primary", eventId=google_event_id).execute()
            logger.info("Evento %s eliminado de Google Calendar.", google_event_id)
            return True
        except HttpError as http_err:
            if http_err.resp.status == 404:
                return True
            logger.error("Error HTTP al eliminar evento de Google Calendar: %s", http_err)
            return False
        except Exception as exc:
            logger.error("Error al eliminar evento de Google Calendar: %s", exc)
            return False
