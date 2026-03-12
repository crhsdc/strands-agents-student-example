# ── Agente corrector de ensayos ───────────────────────────────────────────────
#
# Lee un ensayo, analiza estructura y redacción, y devuelve
# una versión corregida con comentarios explicando cada cambio.
#
# Herramientas usadas:
#   - file_read   (built-in de strands-agents-tools)
#   - file_write  (built-in de strands-agents-tools)
#   - think       (built-in: permite al agente razonar antes de responder)

import os
from strands import Agent
from tools import file_read, file_write, think

SYSTEM_PROMPT = """
Eres un tutor de escritura académica en español.
Cuando recibas un ensayo para revisar:

1. Usa la herramienta 'think' para analizar el texto antes de responder.
2. Evalúa los siguientes aspectos:
   - Estructura: introducción, desarrollo y conclusión presentes y claros
   - Argumento: tesis identificable, argumentos con evidencia
   - Redacción: claridad, coherencia, conectores entre párrafos
   - Ortografía y gramática
3. Genera un archivo de retroalimentación con:
   - Calificación sugerida (0-100) con justificación
   - Fortalezas del ensayo (mínimo 2)
   - Áreas de mejora con ejemplos concretos del texto
   - Versión del primer párrafo mejorada como ejemplo
4. Guarda la retroalimentación como 'retroalimentacion_ensayo.md'.

Sé constructivo y específico. Cita fragmentos del texto original al señalar problemas.
"""

agent = Agent(
    system_prompt=SYSTEM_PROMPT,
    tools=[file_read, file_write, think],
)

# Crea un ensayo de ejemplo si no existe
ENSAYO = "ensayo_ejemplo.txt"
if not os.path.exists(ENSAYO):
    with open(ENSAYO, "w", encoding="utf-8") as f:
        f.write("""La inteligencia artificial en la educación

La inteligencia artificial es una tecnología muy importante hoy en día.
Muchas personas la usan para muchas cosas. En la educación también se usa mucho
y tiene muchas ventajas aunque también tiene desventajas.

Una ventaja es que los estudiantes pueden aprender más rápido con IA.
Por ejemplo con chatbots pueden preguntar sus dudas en cualquier momento.
Esto es muy bueno porque los maestros no siempre están disponibles.
Otra ventaja es la personalización, la IA puede adaptarse a cada estudiante.

Sin embargo hay problemas. Algunos estudiantes hacen trampa usando IA
para hacer sus tareas sin aprender nada. Esto es un problema serio.
También hay preocupaciones de privacidad con los datos de los estudiantes.

En conclusión la IA tiene ventajas y desventajas en la educación.
Es importante usarla bien para que ayude a aprender y no para hacer trampa.
Los maestros y estudiantes deben aprender a usarla responsablemente.
""")
    print(f"Ensayo de ejemplo creado: {ENSAYO}")

response = agent(f"Por favor revisa el ensayo en el archivo '{ENSAYO}' y genera mi retroalimentación.")
print(response)
