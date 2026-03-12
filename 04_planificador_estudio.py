# ── Agente planificador de estudio ───────────────────────────────────────────
#
# Le das los temas del examen y la fecha límite.
# El agente crea un plan de estudio día a día y lo guarda en un archivo.
#
# Herramientas usadas:
#   - current_time  (built-in de strands-agents-tools)
#   - file_write    (built-in de strands-agents-tools)

from strands import Agent
from tools import current_time, file_write

SYSTEM_PROMPT = """
Eres un coach de estudio para estudiantes universitarios.
Cuando te den una lista de temas y una fecha de examen:

1. Consulta la fecha y hora actual con la herramienta disponible.
2. Calcula cuántos días quedan hasta el examen.
3. Distribuye los temas de forma equilibrada entre los días disponibles.
   - Reserva el último día solo para repasar, sin temas nuevos.
   - Asigna más tiempo a los temas marcados como difíciles.
4. Genera el plan en formato Markdown con una tabla por día.
5. Guarda el plan en un archivo llamado 'plan_de_estudio.md'.

Sé realista: no sobrecargues los días. Un estudiante promedio estudia
entre 2 y 4 horas efectivas por día.
"""

agent = Agent(
    system_prompt=SYSTEM_PROMPT,
    tools=[current_time, file_write],
)

response = agent("""
Tengo un examen de Bases de Datos el 2026-03-20.
Los temas son:
- Modelo Entidad-Relación (fácil)
- Normalización: 1FN, 2FN, 3FN (difícil)
- SQL básico: SELECT, WHERE, JOIN (fácil)
- Subconsultas y vistas (difícil)
- Transacciones y control de concurrencia (medio)
- Índices y optimización de consultas (medio)

Crea mi plan de estudio y guárdalo en un archivo.
""")
print(response)
