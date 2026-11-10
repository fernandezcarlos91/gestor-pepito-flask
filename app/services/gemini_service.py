"""
Servicio de integración con Google Gemini API (esqueleto para Fase 5).
No implementa llamadas reales todavía según el alcance de la Fase 1.
"""
from typing import Optional, List


class GeminiService:
    """Clase encargada de gestionar las consultas al modelo Gemini."""

    def __init__(
        self, api_key: Optional[str] = None, model_name: str = "gemini-1.5-flash"
    ):
        # Inicialización diferida para cuando se implemente el chatbot
        self.api_key = api_key
        self.model_name = model_name

    def generate_reply(self, prompt: str, history: Optional[List] = None) -> str:
        """
        Método marcador de posición para generar respuestas del asistente.
        Se implementará en la fase correspondiente a Inteligencia Artificial.
        """
        raise NotImplementedError(
            "El servicio de Gemini se implementará en una fase posterior."
        )
