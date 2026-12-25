"""Lesson 1 · Docker: code from the lesson slides.

Some snippets are fragments shown for teaching; read them
alongside notes.md rather than running the file top to bottom."""


# ----------------------------------------------------------------------
# A Dockerfile for the FastAPI app
# ----------------------------------------------------------------------

FROM python:3.12-slim
WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app/ ./app
RUN useradd --create-home appuser
USER appuser

EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]

# ----------------------------------------------------------------------
# Build, run, and keep secrets out
# ----------------------------------------------------------------------

# .dockerignore
.env
.venv/
__pycache__/
.git/

docker build -t loan-ops-api:1.0 .
docker run -p 8000:8000 --env-file .env loan-ops-api:1.0
curl http://localhost:8000/health

# ----------------------------------------------------------------------
# Worked example: docker compose for local dev
# ----------------------------------------------------------------------

services:
  db:
    image: pgvector/pgvector:pg16
    environment:
      POSTGRES_PASSWORD: localdev
    ports: ["5432:5432"]
  api:
    build: .
    env_file: .env
    environment:
      DATABASE_URL: postgresql://postgres:localdev@db:5432/postgres
    ports: ["8000:8000"]
    depends_on: [db]

# ----------------------------------------------------------------------
# Health and readiness endpoints
# ----------------------------------------------------------------------

@app.get("/health")
def health():
    return {"status": "ok"}                 # process is alive

@app.get("/ready")
def ready():
    db.execute("SELECT 1")                   # can reach the database
    return {"status": "ready", "version": APP_VERSION}

# ----------------------------------------------------------------------
# Multi-stage builds
# ----------------------------------------------------------------------

FROM python:3.12-slim AS build
WORKDIR /src
COPY requirements.txt .
RUN pip wheel --no-cache-dir -r requirements.txt -w /wheels

FROM python:3.12-slim
WORKDIR /app
COPY --from=build /wheels /wheels
RUN pip install --no-cache-dir /wheels/* && rm -rf /wheels
COPY app/ ./app
USER nobody
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
