"""
Servicio de sincronización con Google Calendar API (esqueleto para Fase 6).
No implementa llamadas reales todavía según el alcance de la Fase 1.
"""
from typing import Optional


class GoogleCalendarService:
    """Clase encargada de sincronizar tareas con fecha de vencimiento en Google Calendar."""

    def __init__(self, refresh_token: Optional[str] = None):
        # Token OAuth2 del usuario almacenado en el modelo User
        self.refresh_token = refresh_token

    def sync_task_event(self, task) -> Optional[str]:
        """
        Método marcador de posición para crear o actualizar un evento en Google Calendar.
        Retornará el google_event_id cuando se implemente en fases posteriores.
        """
        raise NotImplementedError(
            "La sincronización con Google Calendar se implementará en una fase posterior."
        )
