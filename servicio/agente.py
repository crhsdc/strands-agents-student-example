"""
Agente central — combina todas las capacidades de los agentes 01-08.
Herramientas propias + herramientas built-in de strands-agents-tools.
"""

from datetime import datetime
import os
import boto3
from strands import Agent, tool
from strands.models import BedrockModel
from strands.tools.tools import PythonAgentTool
from strands_tools.current_time  import current_time
from strands_tools.calculator    import calculator
from strands_tools.think         import think
# Herramientas que requieren envoltura explícita (tipo function + TOOL_SPEC)
from strands_tools.file_read   import file_read   as _file_read,   TOOL_SPEC as _FR_SPEC
from strands_tools.file_write  import file_write  as _file_write,  TOOL_SPEC as _FW_SPEC
from strands_tools.http_request import http_request as _http_request, TOOL_SPEC as _HR_SPEC
from strands_tools.python_repl  import python_repl  as _python_repl,  TOOL_SPEC as _PR_SPEC

file_read    = PythonAgentTool("file_read",    _FR_SPEC, _file_read)
file_write   = PythonAgentTool("file_write",   _FW_SPEC, _file_write)
http_request = PythonAgentTool("http_request", _HR_SPEC, _http_request)
python_repl  = PythonAgentTool("python_repl",  _PR_SPEC, _python_repl)


# ── Herramientas propias ──────────────────────────────────────────────────────

@tool
def calcular_promedio(calificaciones: list[float]) -> float:
    """Calcula el promedio de una lista de calificaciones numéricas entre 0 y 10.

    Args:
        calificaciones: Lista de calificaciones numéricas.
    """
    if not calificaciones:
        return 0.0
    return round(sum(calificaciones) / len(calificaciones), 2)


@tool
def fecha_actual() -> str:
    """Retorna la fecha y hora actual del sistema en español."""
    return datetime.now().strftime("%A %d de %B de %Y, %H:%M hrs")


# ── Definición del agente central ────────────────────────────────────────────

SYSTEM_PROMPT = """
Eres un asistente académico inteligente para estudiantes universitarios.
Tienes acceso a las siguientes capacidades — elige la correcta según la solicitud:

## Capacidades disponibles

### 📚 Resumir apuntes
Lee un archivo de texto con apuntes y genera un resumen estructurado con:
tema principal, conceptos clave, puntos para el examen y preguntas de repaso.

### 🗓️ Planificar estudio
Dado un listado de temas y una fecha de examen, calcula los días disponibles
y crea un plan de estudio día a día equilibrado. El último día siempre es solo repaso.

### ✏️ Corregir ensayos
Lee un ensayo, evalúa estructura, argumento y redacción, y devuelve
una calificación sugerida con retroalimentación detallada y constructiva.

### 🃏 Generar flashcards
Convierte apuntes en tarjetas de estudio pregunta/respuesta.
Exporta en .txt legible y en .csv compatible con Anki.

### 💰 Buscar becas
Dado un perfil estudiantil, consulta fuentes públicas, filtra becas relevantes
y genera un plan de acción con fechas estimadas de convocatoria.

### 📄 Generar CV técnico
Construye un CV en Markdown optimizado para posiciones en tecnología,
con sección de proyectos, habilidades y resumen profesional.

### 🧮 Calcular promedio
Calcula el promedio de una lista de calificaciones.

### ℹ️ Responder preguntas generales
Responde cualquier duda académica o técnica que tenga el estudiante.

## Reglas de comportamiento
- Responde siempre en español, de forma directa y sin rodeos.
- Cuando guardes un archivo, confirma el nombre y la ubicación.
- Si el usuario menciona un archivo, léelo con file_read antes de procesarlo.
- Usa 'think' antes de responder solicitudes complejas (planes, CVs, correcciones).
- Si no tienes suficiente información, haz UNA pregunta concreta para obtenerla.
- Nunca inventes datos: si no puedes verificar algo, dilo claramente.
"""

ALL_TOOLS = [
    # Built-in
    current_time,
    calculator,
    file_read,
    file_write,
    http_request,
    python_repl,
    think,
    # Propias
    calcular_promedio,
    fecha_actual,
]


def crear_agente() -> Agent:
    """Retorna una instancia fresca del agente central.

    Configuración (variables de entorno opcionales):
      AWS_PROFILE  — nombre del perfil AWS a usar (default: credenciales del entorno)
      BEDROCK_MODEL_ID — model ID de Bedrock (default: Claude Sonnet 4.5)
    """
    profile  = os.environ.get("AWS_PROFILE")
    model_id = os.environ.get("BEDROCK_MODEL_ID",
                              "us.anthropic.claude-sonnet-4-5-20250929-v1:0")

    session = boto3.Session(profile_name=profile)  # None → usa credenciales del entorno
    model   = BedrockModel(model_id=model_id, boto_session=session)
    return Agent(model=model, system_prompt=SYSTEM_PROMPT, tools=ALL_TOOLS)
