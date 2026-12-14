# Backend de IA con FastAPI

API REST construida con **FastAPI** que integra dos proveedores de modelos de lenguaje, **OpenAI** (GPT-4o mini) y **Google Gemini**, tras endpoints propios. Incluye un frontend estático mínimo para probarla desde el navegador y está desplegada en Render.

**Demo**: <https://backend-ia-fastapi.onrender.com> — documentación interactiva en `/docs` y comprobación de estado en `/health`. Al ser el plan gratuito de Render, la primera petición puede tardar unos segundos mientras el servicio despierta.

## Endpoints

| Método y ruta | Qué hace | Entrada | Salida |
|---|---|---|---|
| `GET /` | Mensaje de bienvenida | — | `{"message": ...}` |
| `GET /health` | Estado del servicio | — | `{"status": "ok"}` |
| `POST /ask_OpenAI` | Pregunta a OpenAI | `{"question": "..."}` | `{"answer": "..."}` |
| `POST /ask_Gemini_Post` | Pregunta a Gemini | `{"question": "..."}` | `{"answer": "..."}` |
| `GET /askGemini?question=...` | Pregunta a Gemini por query string | `question` | `{"question": ..., "answer": ...}` |
| `GET /ask_Tor_GPT?question=...` | Endpoint experimental contra un servicio externo | `question` | Respuesta del servicio |
| `GET /static/index.html` | Frontend estático de prueba | — | HTML |

Los cuerpos de petición y respuesta están definidos con modelos Pydantic (`app/schemas.py`): `QuestionRequest` y `AnswerResponse`.

## Cómo ejecutarlo en local

Requisitos: Python 3.11 o superior.

```bash
git clone https://github.com/jacoboDev/backend_ia_fastapi.git
cd backend_ia_fastapi
python -m venv .venv
source .venv/bin/activate        # En Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Crea un archivo `.env` en la raíz con tus claves (sin comillas):

```
OPENAI_API_KEY=
GEMINI_API_KEY=
```

Y arranca el servidor desde la raíz del proyecto:

```bash
uvicorn app.main:app --reload
```

La documentación interactiva queda en <http://127.0.0.1:8000/docs> y el frontend de prueba en <http://127.0.0.1:8000/static/index.html>.

Ejemplo de llamada:

```bash
curl -X POST http://127.0.0.1:8000/ask_Gemini_Post \
  -H "Content-Type: application/json" \
  -d '{"question": "Explícame qué es REST en una frase"}'
```

## Tests

Los tests usan `pytest` con el `TestClient` de FastAPI y sustituyen las llamadas a OpenAI y Gemini por dobles de prueba, así que no consumen cuota ni necesitan claves reales:

```bash
pip install pytest httpx
pytest -q
```

## Estructura

```
app/main.py      Aplicación FastAPI: rutas, CORS y archivos estáticos
app/ai.py        Clientes de OpenAI y Gemini (ask_ai / ask_gemini)
app/schemas.py   Modelos Pydantic de entrada y salida
static/          Frontend estático de prueba
test_main.py     Tests con pytest y proveedores mockeados
check_models.py  Utilidad para listar los modelos de Gemini disponibles
Procfile         Comando de arranque en Render
```

## Estado y limitaciones

Proyecto personal de aprendizaje. El CORS está abierto (`*`) y los endpoints no tienen autenticación ni límite de uso: antes de usarlo en serio habría que restringir orígenes, proteger las rutas y no devolver errores internos al cliente.
