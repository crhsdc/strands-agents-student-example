"""
Servicio FastAPI para el agente central.
Expone streaming SSE en /api/chat y sirve el frontend en /.

Inicio:
    pip install -r requirements.txt
    aws configure                    # solo la primera vez
    uvicorn main:app --reload
"""

import json
import os
import traceback
from pathlib import Path

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse, HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from agente import crear_agente, ALL_TOOLS

# ── App ───────────────────────────────────────────────────────────────────────

app = FastAPI(title="Asistente Académico", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

FRONTEND_DIR = Path(__file__).parent / "frontend"
UPLOADS_DIR  = Path(__file__).parent / "uploads"
UPLOADS_DIR.mkdir(exist_ok=True)


# ── Modelos ───────────────────────────────────────────────────────────────────

class ChatRequest(BaseModel):
    mensaje: str
    archivos: list[str] = []   # rutas absolutas de archivos subidos


# ── Helpers SSE ───────────────────────────────────────────────────────────────

def sse(event: str, data: dict) -> str:
    return f"event: {event}\ndata: {json.dumps(data, ensure_ascii=False)}\n\n"


def _tool_preview(tool_name: str, parsed: dict) -> dict:
    """Genera un preview corto del input de una herramienta."""
    if tool_name in ("file_read", "file_write"):
        return {"path": parsed.get("path", "")}
    if tool_name == "calculator":
        return {"expression": parsed.get("expression", "")}
    if tool_name == "http_request":
        return {"url": parsed.get("url", "")}
    if tool_name == "python_repl":
        code = parsed.get("code", "")
        return {"code": (code[:80] + "…") if len(code) > 80 else code}
    if tool_name == "calcular_promedio":
        return {"calificaciones": str(parsed.get("calificaciones", []))}
    return {}


# ── Endpoints ─────────────────────────────────────────────────────────────────

@app.get("/api/capacidades")
def capacidades():
    """Lista las capacidades disponibles del agente para la UI."""
    return [
        {"id": "resumir",    "label": "Resumir apuntes",    "emoji": "📚",
         "prompt": "Resume el archivo '{archivo}' con mis apuntes."},
        {"id": "planificar", "label": "Planificar estudio",  "emoji": "🗓️",
         "prompt": "Crea un plan de estudio para mi examen de {materia} el {fecha}. Los temas son: {temas}"},
        {"id": "corregir",   "label": "Corregir ensayo",     "emoji": "✏️",
         "prompt": "Corrige el ensayo en el archivo '{archivo}' y dame retroalimentación detallada."},
        {"id": "flashcards", "label": "Generar flashcards",  "emoji": "🃏",
         "prompt": "Genera flashcards de estudio a partir del archivo '{archivo}'."},
        {"id": "becas",      "label": "Buscar becas",        "emoji": "💰",
         "prompt": "Busca becas para mi perfil: {perfil}"},
        {"id": "cv",         "label": "Generar CV",          "emoji": "📄",
         "prompt": "Genera mi CV técnico con estos datos: {datos}"},
        {"id": "promedio",   "label": "Calcular promedio",   "emoji": "🧮",
         "prompt": "Calcula mi promedio con estas calificaciones: {calificaciones}"},
    ]


@app.post("/api/upload")
async def upload_file(file: UploadFile = File(...)):
    """Guarda un archivo subido desde la UI para que el agente lo pueda leer."""
    dest = UPLOADS_DIR / file.filename
    content = await file.read()
    dest.write_bytes(content)
    return {"nombre": file.filename, "ruta": str(dest)}


@app.post("/api/chat")
async def chat(req: ChatRequest):
    """
    Endpoint principal de chat con streaming SSE.
    Emite eventos:
      - tool_start    { name, id }
      - tool_thinking { thought, id }
      - tool_end      { name, id, preview }
      - chunk         { text }
      - done          { full_text }
      - error         { message }
    """
    async def generar():
        agente    = crear_agente()
        full_text = []

        # Rastreo por bloque para acumular input de herramientas
        block_tools: dict[int, dict] = {}  # contentBlockIndex -> {name, id, buf}

        # Agregar contexto de archivos al mensaje
        mensaje = req.mensaje
        if req.archivos:
            paths = "\n".join(f"  - {p}" for p in req.archivos)
            mensaje += f"\n\n[Archivos disponibles — usa file_read para leerlos:\n{paths}]"

        try:
            async for evento in agente.stream_async(mensaje):
                inner = evento.get("event", {})

                # ── Inicio de bloque ───────────────────────────────────
                if inner.get("contentBlockStart"):
                    cb    = inner["contentBlockStart"]
                    idx   = cb.get("contentBlockIndex", 0)
                    start = cb.get("start", {})
                    if "toolUse" in start:
                        name    = start["toolUse"].get("name", "herramienta")
                        tool_id = start["toolUse"].get("toolUseId", "")
                        block_tools[idx] = {"name": name, "id": tool_id, "buf": ""}
                        yield sse("tool_start", {"name": name, "id": tool_id})

                # ── Delta de bloque ────────────────────────────────────
                elif inner.get("contentBlockDelta"):
                    cb    = inner["contentBlockDelta"]
                    idx   = cb.get("contentBlockIndex", 0)
                    delta = cb.get("delta", {})

                    if "text" in delta:
                        text = delta["text"]
                        full_text.append(text)
                        yield sse("chunk", {"text": text})

                    elif "toolUse" in delta and idx in block_tools:
                        block_tools[idx]["buf"] += delta["toolUse"].get("input", "")

                # ── Fin de bloque ──────────────────────────────────────
                elif inner.get("contentBlockStop"):
                    idx = inner["contentBlockStop"].get("contentBlockIndex", -1)
                    if idx in block_tools:
                        info = block_tools.pop(idx)
                        try:
                            parsed = json.loads(info["buf"]) if info["buf"] else {}
                        except json.JSONDecodeError:
                            parsed = {}

                        # Herramienta think → emitir razonamiento
                        if info["name"] == "think":
                            thought = parsed.get("thought", info["buf"])
                            if thought:
                                yield sse("tool_thinking", {
                                    "thought": thought,
                                    "id":      info["id"],
                                })

                        preview = _tool_preview(info["name"], parsed)
                        yield sse("tool_end", {
                            "name":    info["name"],
                            "id":      info["id"],
                            "preview": preview,
                        })

            yield sse("done", {"full_text": "".join(full_text)})

        except Exception as e:
            traceback.print_exc()
            yield sse("error", {"message": str(e)})

    return StreamingResponse(generar(), media_type="text/event-stream",
                             headers={"Cache-Control": "no-cache",
                                      "X-Accel-Buffering": "no"})


@app.get("/health")
def health():
    names = [
        getattr(t, "tool_name", None) or getattr(t, "__name__", str(t))
        for t in ALL_TOOLS
    ]
    return {"status": "ok", "tools": names}


# ── Servir frontend ───────────────────────────────────────────────────────────

@app.get("/", response_class=HTMLResponse)
async def root():
    index = FRONTEND_DIR / "index.html"
    return HTMLResponse(index.read_text(encoding="utf-8"))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
