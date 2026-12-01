# Lab 8 — RAG-асистент кафедри БІТ (LangGraph)

Агент на графі LangGraph: `retrieve → generate → (tools → generate)`.
Пошук знань (BM25) по `lab8/knowledge/*.md`, генерація через OpenRouter,
інструмент `query_department_db` виконує SQL SELECT, сформований LLM,
над даними з Лабораторної роботи №4 (in-memory SQLite).

Специфікація (Spec Driven Development): `openspec/specs/department-assistant/spec.md`.

## Встановлення

```bash
uv sync
copy .env.example .env      # Linux/macOS: cp .env.example .env
```

У `.env` вставити ключ з https://openrouter.ai/keys.

## Перевірки

```bash
uv run pytest -v
uv run ruff check .
uv run ruff format --check .
uv run mypy .
```

## Запуск

```bash
uv run python -m lab8.main "Що таке prompt injection?"
uv run python -m lab8.main "Яка форма контролю з криптографії і скільки годин?"
uv run python -m lab8.main "Які дисципліни веде Гасілін і в яких аудиторіях?"
uv run python -m lab8.main          # інтерактивний режим
```

Якщо модель не викликає інструмент, у `.env` вказати конкретну безкоштовну
модель з підтримкою tools (openrouter.ai/models → фільтр FREE + tools).
