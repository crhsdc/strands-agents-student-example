# 07 — Agente buscador de becas
#
# Le das tu perfil estudiantil y el agente consulta fuentes públicas
# de becas, filtra las relevantes y guarda un reporte con pasos a seguir.
#
# Herramientas usadas:
#   - http_request  (built-in: consulta APIs y páginas públicas)
#   - file_write    (built-in)
#   - think         (built-in: razona sobre el perfil antes de filtrar)

from strands import Agent
from tools import http_request, file_write, think

SYSTEM_PROMPT = """
Eres un asesor de becas y financiamiento educativo para estudiantes universitarios.
Cuando recibas el perfil de un estudiante:

1. Usa 'think' para analizar qué tipo de becas aplican a su perfil.
2. Consulta con http_request las siguientes fuentes públicas de becas:
   - ANUIES: https://www.anuies.mx/servicios/d_estrategicos/index.php
   - Becas.mx API pública: https://api.datos.gob.mx/v1/sep-becas (si responde)
   - GitHub awesome-scholarships como referencia de becas internacionales:
     https://raw.githubusercontent.com/iamalnewkirk/awesome-scholarships/master/README.md
3. Con base en la respuesta y en tu conocimiento, lista:
   - Mínimo 5 becas concretas que apliquen al perfil
   - Para cada una: nombre, organización, monto aproximado, requisitos clave, URL
4. Genera un plan de acción con fechas estimadas de convocatoria.
5. Guarda el reporte en 'reporte_becas.md'.

Si alguna URL no responde, indica que no estuvo disponible y continúa
con las que sí funcionaron y con tu conocimiento actualizado.
"""

agent = Agent(
    system_prompt=SYSTEM_PROMPT,
    tools=[http_request, file_write, think],
)

response = agent("""
Mi perfil estudiantil:
- Carrera: Ingeniería en Sistemas Computacionales
- Semestre: 5to semestre
- Promedio: 9.1 / 10
- País: México
- Universidad pública
- Intereses: inteligencia artificial, desarrollo de software
- Situación económica: familia de ingresos medios-bajos
- Inglés: nivel B2 (intermedio-avanzado)
- Sin beca actualmente

Busca becas disponibles para mi perfil y arma mi plan de acción.
""")
print(response)
