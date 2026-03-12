# 02 — Agente con herramientas propias (@tool)
#
# Aquí el agente deja de ser un chatbot y empieza a actuar en el mundo real.
#
# Reglas del decorador @tool:
#   1. Type hints en todos los parámetros  ← obligatorio
#   2. Docstring descriptivo               ← obligatorio, define el contrato
#   Sin estos dos, el agente adivina el schema. Cuando adivina, pasan cosas raras.

from datetime import datetime
from strands import Agent, tool


@tool
def fecha_y_hora() -> str:
    """Retorna la fecha y hora actual del sistema."""
    return datetime.now().strftime("%A %d de %B de %Y, %H:%M hrs")


@tool
def calcular_promedio(calificaciones: list[float]) -> float:
    """Calcula el promedio de una lista de calificaciones numéricas.

    Args:
        calificaciones: Lista de calificaciones entre 0 y 10.
    """
    if not calificaciones:
        return 0.0
    return round(sum(calificaciones) / len(calificaciones), 2)


SYSTEM_PROMPT = """
Eres un asistente para estudiantes universitarios.
Puedes consultar la fecha actual y calcular promedios de calificaciones.
Responde siempre en español, de forma directa.
"""

agent = Agent(
    system_prompt=SYSTEM_PROMPT,
    tools=[fecha_y_hora, calcular_promedio],
)

# El agente decide cuándo y cómo usar cada herramienta.
# Nosotros solo definimos qué hace y cómo se llama.
response = agent(
    "¿Qué día es hoy? Y si mis calificaciones son 8.5, 9, 7, 10 y 6, ¿cuál es mi promedio?"
)
print(response)
