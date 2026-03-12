# ── Agente generador de CV técnico ───────────────────────────────────────────
#
# Le das tus datos y el agente genera un CV en formato Markdown
# optimizado para posiciones en tecnología, con sección de proyectos
# lista para incluir tu agente de AWS Strands.
#
# Herramientas usadas:
#   - think       (built-in: estructura el CV antes de escribirlo)
#   - file_write  (built-in)

from strands import Agent
from tools import think, file_write

SYSTEM_PROMPT = """
Eres un experto en reclutamiento tecnológico y redacción de CVs para la industria tech.
Cuando recibas el perfil de un estudiante:

1. Usa 'think' para identificar cómo presentar mejor su experiencia.
2. Genera un CV en Markdown con estas secciones en orden:
   - Encabezado (nombre, contacto, LinkedIn, GitHub)
   - Resumen profesional (3 líneas máximo, orientado a la posición objetivo)
   - Habilidades técnicas (agrupadas por categoría)
   - Proyectos destacados (primero, antes que educación — es lo más valioso)
   - Educación
   - Experiencia (si aplica)
   - Certificaciones / Cursos relevantes (si aplica)
3. Para cada proyecto usa el formato:
   **Nombre del proyecto** | tecnologías usadas
   - Qué hace (una oración con verbo de acción)
   - Impacto o resultado medible si existe
   - Link al repositorio si se proporciona
4. El lenguaje debe ser activo y orientado a resultados.
   Mal:  "Trabajé en el desarrollo de..."
   Bien: "Desarrollé un agente de IA que..."
5. Guarda el CV como 'mi_cv.md'.

Regla de oro: si algo no agrega valor, no va. Un CV de 1 página es mejor que uno de 3.
"""

agent = Agent(
    system_prompt=SYSTEM_PROMPT,
    tools=[think, file_write],
)

response = agent("""
Mis datos para el CV:

Nombre: [Tu Nombre]
Email: tu@email.com
LinkedIn: linkedin.com/in/tu-usuario
GitHub: github.com/tu-usuario
Ciudad: Ciudad de México, México

Posición objetivo: Desarrollador de Software / ML Engineer (prácticas o primer empleo)

Educación:
- Ingeniería en Sistemas Computacionales, UNAM (2022 - presente, 5to semestre)
- Promedio: 9.1

Proyectos:
1. Agente de IA con AWS Strands (este semestre)
   - Agente que resume apuntes universitarios usando Amazon Bedrock
   - Herramientas: AWS Strands, Python, Amazon Bedrock (Claude)
   - GitHub: github.com/tu-usuario/agente-resumidor

2. Sistema de inventario web (proyecto escolar)
   - App web para gestión de inventario de una tienda local
   - Herramientas: Flask, SQLite, HTML/CSS, Bootstrap
   - GitHub: github.com/tu-usuario/inventario-web

3. Análisis de datos de tráfico CDMX (proyecto escolar)
   - Análisis exploratorio con visualizaciones de datos abiertos de tráfico
   - Herramientas: Python, Pandas, Matplotlib, Jupyter

Habilidades técnicas:
- Lenguajes: Python, JavaScript, SQL, Java (básico)
- Frameworks: Flask, React (básico)
- IA/ML: AWS Strands, Amazon Bedrock, Pandas, scikit-learn (básico)
- Cloud: AWS (Bedrock, S3, EC2 básico)
- Herramientas: Git, GitHub, VS Code, Linux

Certificaciones:
- AWS Cloud Practitioner Essentials (en curso)
- Python for Everybody — Coursera (completado)

Idiomas: Español (nativo), Inglés (B2)
""")
print(response)
