"""Tests de la API de backend_ia_fastapi.

Sustituye el test_main.py actual (que era otra app de ejemplo, no un test).
Las llamadas a OpenAI y Gemini se mockean: no se consume cuota ni hacen
falta claves reales. Ejecutar desde la raíz del repo con `pytest -q`
(requiere `pip install pytest httpx` además de requirements.txt).
"""

import os

# app/ai.py crea los clientes de OpenAI y Gemini al importarse y OpenAI
# exige una clave presente, aunque sea ficticia. Se fijan ANTES de importar
# la app para que los tests funcionen sin .env ni claves reales.
os.environ.setdefault("OPENAI_API_KEY", "test-key")
os.environ.setdefault("GEMINI_API_KEY", "test-key")

import pytest
from fastapi.testclient import TestClient

from app import main


@pytest.fixture()
def client(monkeypatch):
    # app/main.py importa ask_ai y ask_gemini por nombre, así que el doble
    # se inyecta sobre el módulo main, no sobre app.ai.
    monkeypatch.setattr(main, "ask_ai", lambda question: f"OpenAI responde a: {question}")
    monkeypatch.setattr(main, "ask_gemini", lambda question: f"Gemini responde a: {question}")
    return TestClient(main.app)


def test_root(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_ask_openai(client):
    response = client.post("/ask_OpenAI", json={"question": "¿Qué es REST?"})
    assert response.status_code == 200
    assert response.json() == {"answer": "OpenAI responde a: ¿Qué es REST?"}


def test_ask_gemini_post(client):
    response = client.post("/ask_Gemini_Post", json={"question": "¿Qué es REST?"})
    assert response.status_code == 200
    assert response.json() == {"answer": "Gemini responde a: ¿Qué es REST?"}


def test_ask_gemini_get(client):
    response = client.get("/askGemini", params={"question": "Hola"})
    assert response.status_code == 200
    assert response.json() == {"question": "Hola", "answer": "Gemini responde a: Hola"}


def test_ask_requires_question(client):
    # Sin el campo obligatorio, Pydantic debe responder 422.
    response = client.post("/ask_Gemini_Post", json={})
    assert response.status_code == 422
