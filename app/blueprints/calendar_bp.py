"""
Blueprint de Calendario y Agenda (calendar_bp).
Gestiona la visualización del calendario mensual de tareas con fecha de vencimiento,
la lista mensual de actividades y la integración/sincronización con Google Calendar.
"""
import calendar
from collections import defaultdict
from datetime import datetime, date, timedelta
from typing import Dict, List, Any, Optional

from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    session,
)
from flask_login import login_required, current_user
from app.extensions import db
from app.models import Task, Project
from app.blueprints.projects import get_accessible_projects
from app.services.google_calendar import GoogleCalendarService

calendar_bp = Blueprint("calendar", __name__)

# Nombres de meses en español para la cabecera y navegación
MONTH_NAMES_ES = [
    "",
    "Enero",
    "Febrero",
    "Marzo",
    "Abril",
    "Mayo",
    "Junio",
    "Julio",
    "Agosto",
    "Septiembre",
    "Octubre",
    "Noviembre",
    "Diciembre",
]

# Días de la semana abreviados y completos en español (primer día: Lunes)
WEEKDAYS_ES = [
    {"short": "Lun", "full": "Lunes"},
    {"short": "Mar", "full": "Martes"},
    {"short": "Mié", "full": "Miércoles"},
    {"short": "Jue", "full": "Jueves"},
    {"short": "Vie", "full": "Viernes"},
    {"short": "Sáb", "full": "Sábado"},
    {"short": "Dom", "full": "Domingo"},
]


@calendar_bp.route("/")
@login_required
def calendar_view():
    """
    Vista principal del calendario:
    - Muestra la cuadrícula del mes solicitado (o actual) con las tareas con due_date.
    - Permite filtrar los compromisos por emprendimiento (?project_id=X) o ver todos juntos.
    - Proporciona navegación a mes anterior, mes siguiente y retorno al día de hoy,
      preservando el filtro de emprendimiento seleccionado.
    - Presenta un listado cronológico de las tareas del mes seleccionado.
    - Informa el estado de sincronización con Google Calendar.
    """
    today = datetime.now().date()

    # Obtener y validar año y mes desde los parámetros query
    try:
        year = int(request.args.get("year", today.year))
    except (ValueError, TypeError):
        year = today.year

    try:
        month = int(request.args.get("month", today.month))
    except (ValueError, TypeError):
        month = today.month

    # Asegurar rangos válidos
    if month < 1 or month > 12:
        month = today.month
    if year < 2000 or year > 2100:
        year = today.year

    # Obtener lista de emprendimientos disponibles para la usuaria
    projects = get_accessible_projects(current_user.id)

    # Leer y validar el parámetro opcional project_id (entero positivo o None)
    raw_project_id = request.args.get("project_id", "")
    selected_project_id: Optional[int] = None
    if raw_project_id:
        try:
            parsed_id = int(str(raw_project_id).strip())
            if parsed_id > 0 and any(p.id == parsed_id for p in projects):
                selected_project_id = parsed_id
        except (ValueError, TypeError):
            selected_project_id = None

    # Proyecto activo correspondiente al filtro
    active_project = (
        next((p for p in projects if p.id == selected_project_id), None)
        if selected_project_id
        else None
    )

    # Cálculo de meses anterior y siguiente para navegación
    if month == 1:
        prev_year = year - 1
        prev_month = 12
    else:
        prev_year = year
        prev_month = month - 1

    if month == 12:
        next_year = year + 1
        next_month = 1
    else:
        next_year = year
        next_month = month + 1

    # Construcción de la cuadrícula con semanas (lunes a domingo)
    cal = calendar.Calendar(firstweekday=0)
    month_weeks_dates = cal.monthdatescalendar(year, month)

    first_display_date = month_weeks_dates[0][0]
    last_display_date = month_weeks_dates[-1][-1]

    # Rango de consulta para cubrir todos los días visibles en la cuadrícula
    range_start = datetime.combine(first_display_date, datetime.min.time())
    range_end = datetime.combine(last_display_date + timedelta(days=1), datetime.min.time())

    # Consultar tareas del usuario autenticado que tengan due_date dentro de los días visibles
    grid_filters = [
        Task.user_id == current_user.id,
        Task.due_date.isnot(None),
        Task.due_date >= range_start,
        Task.due_date < range_end,
    ]
    if selected_project_id is not None:
        grid_filters.append(Task.project_id == selected_project_id)

    tasks_query = (
        Task.query.filter(*grid_filters)
        .order_by(Task.due_date.asc(), Task.priority.desc())
        .all()
    )

    # Agrupar tareas por fecha exacta (date)
    tasks_by_date: Dict[date, List[Task]] = defaultdict(list)
    for t in tasks_query:
        if t.due_date:
            tasks_by_date[t.due_date.date()].append(t)

    # Construir estructura de semanas con metadatos para la plantilla Jinja
    calendar_weeks = []
    for week in month_weeks_dates:
        week_days = []
        for day_dt in week:
            week_days.append(
                {
                    "date": day_dt,
                    "day_number": day_dt.day,
                    "is_current_month": (day_dt.month == month),
                    "is_today": (day_dt == today),
                    "tasks": tasks_by_date.get(day_dt, []),
                }
            )
        calendar_weeks.append(week_days)

    # Listado específico de las tareas del mes seleccionado (ordenadas cronológicamente)
    month_start = datetime(year, month, 1)
    if month == 12:
        month_end = datetime(year + 1, 1, 1)
    else:
        month_end = datetime(year, month + 1, 1)

    month_filters = [
        Task.user_id == current_user.id,
        Task.due_date.isnot(None),
        Task.due_date >= month_start,
        Task.due_date < month_end,
    ]
    if selected_project_id is not None:
        month_filters.append(Task.project_id == selected_project_id)

    month_tasks = (
        Task.query.filter(*month_filters)
        .order_by(Task.due_date.asc())
        .all()
    )

    # Estado de configuración y conexión con Google Calendar
    google_configured = GoogleCalendarService.is_configured()
    google_connected = bool(current_user.google_refresh_token)

    return render_template(
        "calendar/index.html",
        page_title="Calendario y Agenda",
        year=year,
        month=month,
        month_name=MONTH_NAMES_ES[month],
        weekdays=WEEKDAYS_ES,
        weeks=calendar_weeks,
        month_tasks=month_tasks,
        prev_year=prev_year,
        prev_month=prev_month,
        next_year=next_year,
        next_month=next_month,
        today=today,
        projects=projects,
        selected_project_id=selected_project_id,
        active_project=active_project,
        google_configured=google_configured,
        google_connected=google_connected,
    )


@calendar_bp.route("/connect")
@login_required
def google_connect():
    """Inicia el flujo de autorización OAuth2 redirigiendo a la pantalla de consentimiento de Google."""
    if not GoogleCalendarService.is_configured():
        flash(
            "Google Calendar no está configurado. Por favor define GOOGLE_CLIENT_ID y "
            "GOOGLE_CLIENT_SECRET en las variables de entorno (.env).",
            "warning",
        )
        return redirect(url_for("calendar.calendar_view"))

    try:
        auth_url, state = GoogleCalendarService.get_authorization_url()
        session["google_oauth_state"] = state
        return redirect(auth_url)
    except Exception as exc:
        flash(
            f"No se pudo iniciar la conexión con Google Calendar: {str(exc)}",
            "danger",
        )
        return redirect(url_for("calendar.calendar_view"))


@calendar_bp.route("/oauth/callback")
@login_required
def google_callback():
    """
    Ruta de retorno (redirect URI) tras el consentimiento de Google.
    Recibe el código de autorización, canjea el refresh_token y lo almacena en el usuario.
    """
    # Verificar si el usuario canceló o hubo error en Google
    error = request.args.get("error")
    if error:
        flash(
            f"Autorización con Google cancelada o denegada ({error}).",
            "info",
        )
        return redirect(url_for("calendar.calendar_view"))

    code = request.args.get("code")
    if not code:
        flash("No se recibió código de autorización desde Google.", "warning")
        return redirect(url_for("calendar.calendar_view"))

    saved_state = session.pop("google_oauth_state", None)
    incoming_state = request.args.get("state")

    refresh_token = GoogleCalendarService.exchange_code_for_token(
        code=code, state=incoming_state or saved_state
    )

    if refresh_token:
        current_user.google_refresh_token = refresh_token
        db.session.commit()
        flash(
            "¡Cuenta de Google Calendar vinculada con éxito! Tus tareas con fecha pueden sincronizarse.",
            "success",
        )
    else:
        flash(
            "No fue posible obtener el token de actualización de Google. "
            "Asegúrate de otorgar los permisos en la pantalla de consentimiento e inténtalo de nuevo.",
            "danger",
        )

    return redirect(url_for("calendar.calendar_view"))


@calendar_bp.route("/disconnect")
@login_required
def google_disconnect():
    """Desvincula la cuenta de Google Calendar eliminando el refresh_token almacenado."""
    if current_user.google_refresh_token:
        current_user.google_refresh_token = None
        db.session.commit()
        flash("Tu cuenta de Google Calendar se ha desvinculado correctamente.", "info")
    else:
        flash("No existía una cuenta de Google Calendar vinculada.", "info")

    return redirect(url_for("calendar.calendar_view"))


@calendar_bp.route("/sync", methods=["GET", "POST"])
@login_required
def google_sync():
    """
    Sincroniza manualmente todas las tareas del usuario con due_date hacia Google Calendar.
    Crea eventos nuevos o actualiza los existentes, almacenando google_event_id.
    """
    if not current_user.google_refresh_token:
        flash(
            "Debes vincular tu cuenta de Google Calendar antes de sincronizar tareas.",
            "warning",
        )
        return redirect(url_for("calendar.calendar_view"))

    tasks_to_sync = (
        Task.query.filter(
            Task.user_id == current_user.id,
            Task.due_date.isnot(None),
        )
        .order_by(Task.due_date.asc())
        .all()
    )

    if not tasks_to_sync:
        flash("No tienes tareas con fecha de vencimiento para sincronizar.", "info")
        return redirect(url_for("calendar.calendar_view"))

    service = GoogleCalendarService(current_user.google_refresh_token)
    synced_count = 0
    error_count = 0

    for task in tasks_to_sync:
        try:
            event_id = service.sync_task_event(task)
            if event_id:
                task.google_event_id = event_id
                task.sync_pending = False
                synced_count += 1
            else:
                task.sync_pending = True
                error_count += 1
        except Exception:
            task.sync_pending = True
            error_count += 1

    db.session.commit()

    if synced_count > 0 and error_count == 0:
        flash(
            f"¡Sincronización exitosa! Se sincronizaron {synced_count} tareas en Google Calendar.",
            "success",
        )
    elif synced_count > 0 and error_count > 0:
        flash(
            f"Sincronización parcial: {synced_count} tareas sincronizadas y {error_count} con error.",
            "warning",
        )
    else:
        flash(
            "No se pudieron sincronizar las tareas con Google Calendar. Verifica la validez de tu conexión.",
            "danger",
        )

    return redirect(url_for("calendar.calendar_view"))
