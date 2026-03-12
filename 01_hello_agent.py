# 01 — El agente más sencillo posible
#
# Sin herramientas. Solo un modelo y un system prompt claro.
# El system prompt es el contrato con el agente:
#   vago = resultados impredecibles, específico = resultados consistentes.
#
# Antes de correr:
#   pip install -r requirements.txt
#   aws configure

from strands import Agent

# El system prompt es el contrato con el agente.
# Vago = resultados raros. Específico = resultados predecibles.
SYSTEM_PROMPT = """
Eres un asistente útil para estudiantes universitarios.
Responde siempre en español, de forma clara y sin rodeos.
Si no sabes algo, dilo directamente.
"""

agent = Agent(system_prompt=SYSTEM_PROMPT)

response = agent("Explícame qué es un agente de IA en dos oraciones.")
print(response)
