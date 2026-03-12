# Demos — AWS Strands Agents

Ejemplos progresivos de agentes de IA construidos con [AWS Strands SDK](https://github.com/strands-agents/sdk-python).

## Requisitos

- Python 3.11+
- Cuenta AWS con acceso a Amazon Bedrock habilitado (Claude Sonnet)

```bash
pip install -r requirements.txt
aws configure   # Access Key, Secret Key, región (us-east-1)
```

## Ejemplos

| Archivo | Qué hace |
|---|---|
| `01_hello_agent.py` | Agente mínimo con system prompt |
| `02_agente_con_herramienta.py` | Herramientas propias con `@tool` |
| `03_agente_resumidor.py` | Lee archivos y genera resúmenes |
| `04_planificador_estudio.py` | Plan de estudio día a día con `file_write` |
| `05_corrector_ensayo.py` | Corrección de ensayos con `think` |
| `06_generador_flashcards.py` | Flashcards en `.txt` y `.csv` para Anki |
| `07_agente_becas.py` | Búsqueda de becas con `http_request` |
| `08_agente_cv.py` | CV técnico en Markdown |

Ejecuta cualquier ejemplo directamente:

```bash
python 01_hello_agent.py
```

## Servicio completo

`servicio/` contiene un agente central con todas las capacidades expuesto como
API HTTP con interfaz web incluida.

```bash
cd servicio
pip install -r requirements.txt
uvicorn main:app --reload
# → http://localhost:8000
```

Ver `servicio/README.md` para detalles de la API y solución de problemas.
