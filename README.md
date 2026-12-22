# Google Decision

Ejemplo mínimo de uso de la API Decisions de Google GenAI (`google-genai`).

## Requisitos

- Python 3.14 o superior
- [uv](https://docs.astral.sh/uv/)
- [just](https://github.com/casey/just)
- Una clave de API en la variable de entorno `GEMINI_API_KEY` (exportada en tu
  shell o definida en un archivo `.env` a partir de `.env.example`)

## Configuración y ejecución

```bash
cp .env.example .env  # opcional si ya exportas GEMINI_API_KEY
uv sync
just run
```

También puedes ejecutarlo directamente con `uv`:

```bash
uv run decision
uv run python -m decision
```

## Comandos de desarrollo

```bash
just check      # Ejecuta lint, typecheck y comprobación de formato
just lint       # Ejecuta ruff check
just typecheck  # Ejecuta ty check
just fmt        # Formatea el código con ruff format
```
