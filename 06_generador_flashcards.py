# ── Agente generador de flashcards ───────────────────────────────────────────
#
# Lee tus apuntes y genera tarjetas de estudio (flashcards) en formato
# pregunta / respuesta, listas para importar en Anki o estudiar directo.
#
# Herramientas usadas:
#   - file_read    (built-in)
#   - file_write   (built-in)
#   - python_repl  (built-in: ejecuta código Python para formatear la salida)

import os
from strands import Agent
from tools import file_read, file_write, python_repl

SYSTEM_PROMPT = """
Eres un experto en técnicas de memorización y estudio activo.
Cuando recibas apuntes de clase:

1. Lee el archivo con file_read.
2. Identifica los conceptos clave, definiciones, fórmulas y relaciones importantes.
3. Genera entre 10 y 15 flashcards con este formato:
   PREGUNTA: [pregunta clara y específica]
   RESPUESTA: [respuesta concisa, máximo 2 oraciones]
4. Usa python_repl para exportar las flashcards en dos formatos:
   a) 'flashcards.txt'  — formato legible para estudiar directamente
   b) 'flashcards.csv'  — formato compatible con Anki (pregunta;respuesta)
5. Imprime un resumen de cuántas flashcards se generaron y de qué tipo.

Prioriza conceptos que suelen aparecer en exámenes:
definiciones, comparaciones, ventajas/desventajas, pasos de procesos.
"""

agent = Agent(
    system_prompt=SYSTEM_PROMPT,
    tools=[file_read, file_write, python_repl],
)

# Reutiliza los apuntes del ejemplo 01 si existen, o crea unos nuevos
APUNTES = "apuntes_ejemplo.txt"
if not os.path.exists(APUNTES):
    with open(APUNTES, "w", encoding="utf-8") as f:
        f.write("""
Clase: Introducción a Redes Neuronales

Una red neuronal es un modelo computacional inspirado en el cerebro humano.
Está formada por capas: entrada, capas ocultas y capa de salida.
Cada capa contiene neuronas artificiales conectadas con pesos ajustables.

Entrenamiento: se usa backpropagation + descenso de gradiente para ajustar pesos.
El objetivo es minimizar la función de pérdida (loss function).

Funciones de activación comunes:
- ReLU: f(x) = max(0, x). Rápida, evita el problema del gradiente desvaneciente.
- Sigmoid: f(x) = 1/(1+e^-x). Salida entre 0 y 1, usada en clasificación binaria.
- Softmax: distribuye probabilidades entre múltiples clases. Útil en la capa final.

Problemas comunes:
- Overfitting: el modelo memoriza entrenamiento pero falla con datos nuevos.
  Solución: dropout, regularización L1/L2, más datos.
- Underfitting: el modelo es demasiado simple. Solución: más capas o neuronas.

Tipos de redes:
- CNN (Convolucional): imágenes y señales, detecta patrones espaciales.
- RNN (Recurrente): secuencias de texto o tiempo, tiene memoria.
- Transformer: base de GPT, BERT, Claude. Usa mecanismo de atención.
        """)

response = agent(
    f"Lee mis apuntes de '{APUNTES}' y genera mis flashcards de estudio."
)
print(response)
