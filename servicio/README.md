# Asistente Académico — AWS Strands

Agente central con todas las capacidades académicas, expuesto como servicio HTTP con frontend incluido.

---

## Requisitos previos

| Requisito | Versión mínima | Verificar |
|---|---|---|
| Python | 3.11+ | `python3 --version` |
| pip | cualquiera | `pip3 --version` |
| Cuenta AWS | activa | [console.aws.amazon.com](https://console.aws.amazon.com) |
| AWS CLI | cualquiera | `aws --version` |
| Acceso a Amazon Bedrock | habilitado en tu región | Ver sección abajo |

### Habilitar Amazon Bedrock

1. Abre [Amazon Bedrock → Model access](https://console.aws.amazon.com/bedrock/home#/modelaccess)
2. Haz clic en **Manage model access**
3. Habilita **Anthropic Claude 3.5 Sonnet** (o el modelo que prefieras)
4. Espera a que el estado cambie a **Access granted** (puede tardar unos minutos)

---

## Instalación

### 1. Instalar dependencias

```bash
cd demo/servicio
pip install -r requirements.txt
```

### 2. Configurar credenciales AWS

```bash
aws configure
```

Ingresa cuando se te solicite:

```
AWS Access Key ID:     [tu access key]
AWS Secret Access Key: [tu secret key]
Default region name:   us-east-1        ← recomendado para Bedrock
Default output format: json
```

> **¿Dónde obtengo las credenciales?**
> AWS Console → IAM → Users → Tu usuario → Security credentials → Create access key

---

## Iniciar el servicio

```bash
cd demo/servicio
uvicorn main:app --reload
```

Salida esperada:

```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Application startup complete.
```

---

## Abrir el frontend

Con el servicio corriendo, abre en el navegador:

```
http://localhost:8000
```

El frontend se sirve automáticamente desde `frontend/index.html` — no requiere instalación adicional ni servidor separado.

---

## API Reference

### `POST /api/chat`

Endpoint principal. Devuelve una respuesta en streaming via **Server-Sent Events (SSE)**.

**Request:**
```json
{ "mensaje": "Resume el archivo apuntes.txt" }
```

**Eventos SSE emitidos:**

| Evento | Payload | Descripción |
|---|---|---|
| `tool_start` | `{ "name": "file_read" }` | El agente comenzó a usar una herramienta |
| `tool_end` | `{ "name": "file_read" }` | La herramienta terminó su ejecución |
| `chunk` | `{ "text": "..." }` | Fragmento de texto de la respuesta |
| `done` | `{ "full_text": "..." }` | Respuesta completa finalizada |
| `error` | `{ "message": "..." }` | Error durante la ejecución |

---

### `POST /api/upload`

Sube un archivo para que el agente pueda leerlo.

**Request:** `multipart/form-data` con campo `file`

**Response:**
```json
{ "nombre": "apuntes.txt", "ruta": "/ruta/absoluta/uploads/apuntes.txt" }
```

Los archivos se guardan en `demo/servicio/uploads/`.

---

### `GET /api/capacidades`

Retorna la lista de acciones rápidas disponibles en la UI.

---

### `GET /health`

Verifica que el servicio esté corriendo y lista las herramientas activas.

```json
{
  "status": "ok",
  "tools": ["current_time", "calculator", "file_read", "file_write", ...]
}
```

---

## Opciones de inicio

### Puerto personalizado

```bash
uvicorn main:app --reload --port 8080
```

### Accesible desde otros dispositivos en la red local

```bash
uvicorn main:app --reload --host 0.0.0.0
# → http://TU_IP_LOCAL:8000
```

### Sin recarga automática (producción)

```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 2
```

---

## Estructura de archivos

```
servicio/
├── agente.py          ← Agente central + definición de herramientas
├── main.py            ← Servicio FastAPI (SSE, upload, rutas)
├── requirements.txt   ← Dependencias Python
├── uploads/           ← Archivos subidos por la UI (creado automáticamente)
└── frontend/
    └── index.html     ← Interfaz web completa (sin dependencias externas)
```

---

## Solución de problemas

### `NoCredentialsError` o `Unable to locate credentials`

Las credenciales de AWS no están configuradas.

```bash
aws configure
# o verifica que existan:
cat ~/.aws/credentials
```

---

### `AccessDeniedException` al llamar al agente

Tu usuario de IAM no tiene permisos para invocar modelos de Bedrock.

Agrega esta política a tu usuario en IAM:

```json
{
  "Effect": "Allow",
  "Action": ["bedrock:InvokeModel", "bedrock:InvokeModelWithResponseStream"],
  "Resource": "*"
}
```

---

### `ValidationException: model not found` o el modelo no responde

El modelo no está habilitado en tu región.

1. Verifica en Bedrock → Model access que el modelo tenga **Access granted**
2. Asegúrate que tu región en `aws configure` sea donde habilitaste el modelo

---

### El frontend carga pero el chat no responde

1. Verifica que el servidor esté corriendo: `http://localhost:8000/health`
2. Revisa la terminal donde corre `uvicorn` — el error aparece ahí
3. Abre DevTools en el navegador (F12) → Console para ver errores de red

---

### `ModuleNotFoundError`

Alguna dependencia no está instalada.

```bash
pip install -r requirements.txt
```

---

## Herramientas del agente

| Herramienta | Origen | Qué hace |
|---|---|---|
| `current_time` | strands-agents-tools | Fecha y hora actual |
| `calculator` | strands-agents-tools | Cálculos matemáticos |
| `file_read` | strands-agents-tools | Lee archivos del sistema |
| `file_write` | strands-agents-tools | Escribe archivos del sistema |
| `http_request` | strands-agents-tools | Realiza peticiones HTTP |
| `python_repl` | strands-agents-tools | Ejecuta código Python |
| `think` | strands-agents-tools | Razonamiento interno antes de responder |
| `calcular_promedio` | propia | Promedio de calificaciones |
| `fecha_actual` | propia | Fecha formateada en español |
