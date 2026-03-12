# 03 — Agente resumidor de apuntes
#
# Lee un archivo de texto con apuntes y genera un resumen estructurado.
# Usa herramientas propias con @tool: leer_archivo y guardar_resumen.

import os
from strands import Agent, tool


@tool
def leer_archivo(ruta: str) -> str:
    """Lee el contenido de un archivo de texto plano desde el sistema de archivos.

    Args:
        ruta: Ruta absoluta o relativa al archivo .txt que se quiere leer.
    """
    if not os.path.exists(ruta):
        return f"Error: no se encontró el archivo '{ruta}'."
    with open(ruta, "r", encoding="utf-8") as f:
        return f.read()


@tool
def guardar_resumen(contenido: str, ruta_salida: str) -> str:
    """Guarda texto en un archivo de salida.

    Args:
        contenido:    Texto que se escribirá en el archivo.
        ruta_salida:  Ruta del archivo donde se guardará el resultado.
    """
    with open(ruta_salida, "w", encoding="utf-8") as f:
        f.write(contenido)
    return f"Resumen guardado en '{ruta_salida}'."


SYSTEM_PROMPT = """
Eres un asistente de estudio para estudiantes universitarios.
Cuando recibas apuntes o notas de clase, genera un resumen con esta estructura:

## Tema principal
## Conceptos clave (máximo 5 bullets)
## Lo que debes recordar para el examen
## Preguntas de repaso (3 preguntas concretas)

Responde siempre en español. Sé directo y útil.
"""

agent = Agent(
    system_prompt=SYSTEM_PROMPT,
    tools=[leer_archivo, guardar_resumen],
)

# Crea un archivo de apuntes de ejemplo si no existe
APUNTES = "apuntes_ejemplo.txt"
if not os.path.exists(APUNTES):
    with open(APUNTES, "w", encoding="utf-8") as f:
        f.write("""
Clase: Introducción a Redes Neuronales
Fecha: hoy

Una red neuronal es un modelo computacional inspirado en el cerebro humano.
Está formada por capas de neuronas artificiales: entrada, ocultas y salida.

El proceso de entrenamiento ajusta los pesos de las conexiones usando
un algoritmo llamado backpropagation junto con descenso de gradiente.

La función de activación decide si una neurona "se activa" o no.
Las más comunes son ReLU, Sigmoid y Softmax.

El overfitting ocurre cuando el modelo memoriza los datos de entrenamiento
pero falla con datos nuevos. Se combate con dropout y regularización.

Tipos de redes: feedforward, convolucionales (CNN), recurrentes (RNN),
transformers. Los transformers son la base de modelos como GPT y Claude.
        """)
    print(f"Archivo de apuntes de ejemplo creado: {APUNTES}")

response = agent(
    f"Lee el archivo '{APUNTES}', genera un resumen estructurado "
    f"y guárdalo en 'resumen_{APUNTES}'."
)
print(response)
