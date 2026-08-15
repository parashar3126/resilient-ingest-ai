# Resilient-Ingest-AI ??
> **Autonomous Multi-Source Web Extraction & Schema Normalization Engine with AI Self-Healing Fallback.**

[![CI Pipeline](https://github.com/parashar3126/resilient-ingest-ai/actions/workflows/ci.yml/badge.svg)](https://github.com/parashar3126/resilient-ingest-ai)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110+-009688.svg)](https://fastapi.tiangolo.com)
[![Pydantic v2](https://img.shields.io/badge/Pydantic-v2-E92063.svg)](https://docs.pydantic.dev/)

---

## ?? Architecture Overview

Traditional web scrapers break when target sites update DOM structures or CSS classes. **Resilient-Ingest-AI** solves this brittle dependency by pairing high-throughput asynchronous network fetching with an autonomous LLM-driven self-healing layer.

\\\mermaid
flowchart LR
    A[Client Request] --> B[FastAPI Gateway]
    B --> C[Async Web Fetcher]
    C -->|Fetch HTML| D{Deterministic DOM Parser}
    D -->|Success| G[Pydantic Schema Validation]
    D -->|Selector Drift / Fail| E[DOM Truncator & Sanitizer]
    E --> F[Gemini Flash LLM Healer]
    F --> G
    G --> H[Structured JSON Result]
\\\

---

## ? Key Features

- **Asynchronous Network Engine**: Built on \httpx\ and \syncio\ with connection pooling, exponential backoff, and dynamic retry handling.
- **Autonomous Self-Healing Layer**: Automatically falls back to LLM-driven semantic extraction when deterministic parsing fails due to DOM drift.
- **Strict Schema Enforcement**: Validates and normalizes all incoming and outgoing payloads via Pydantic v2 schemas.
- **Structured JSON Logging**: Zero unformatted print calls; fully integrated with \structlog\ for production observability.
- **Test-Driven Architecture**: Fully mocked unit and integration test suite with automated GitHub Actions CI/CD workflows.

---

## ??? Tech Stack

- **Core Engine:** Python 3.11+, AsyncIO, HTTPX, BeautifulSoup4
- **API Gateway:** FastAPI, Uvicorn
- **AI / LLM Fallback:** Google GenAI SDK (Gemini 2.5 Flash)
- **Validation & Settings:** Pydantic v2, Pydantic-Settings
- **Testing & Tooling:** Pytest, Pytest-Asyncio, GitHub Actions CI

---

## ? Quickstart

### 1. Clone & Setup
\\\ash
git clone https://github.com/parashar3126/resilient-ingest-ai.git
cd resilient-ingest-ai
python -m venv venv
source venv/bin/activate  # On Windows: .\\venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
\\\

### 2. Run Tests
\\\ash
python -m pytest
\\\

### 3. Start REST Server
\\\ash
uvicorn src.api.main:app --reload
\\\
Visit interactive docs at: \http://127.0.0.1:8000/docs\

---

## ?? Author
**Amit** - Senior Full-Stack & Automation Architect  
- GitHub: [@parashar3126](https://github.com/parashar3126)
