# Lesson 1 · Docker

Part of [Course 7: Deploying for Customers](../README.md).


### Why containers

Containers solve the works on my machine problem. You package everything the app needs into one portable unit. An image is a frozen snapshot: your code, the Python version, and every dependency. A container is a running copy of that image. And every major cloud can run containers, so the same image works in AWS, Google Cloud or Azure.

- "Works on my machine" → works everywhere
- Image = app + Python + dependencies, frozen
- Container = a running instance of an image
- Every cloud runs containers: ECS, Cloud Run, Azure

### A Dockerfile for the FastAPI app

Here's a Dockerfile for the FastAPI service. Start from a slim, official Python image. Copy the requirements file and install dependencies first. Docker caches this step, so rebuilds are fast when only your code changes. Then copy the code, and switch to a non-root user, which is a basic security requirement in most banks. Finally, start the app with uvicorn, listening on port eight thousand.

```python
FROM python:3.12-slim
WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app/ ./app
RUN useradd --create-home appuser
USER appuser

EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Build, run, and keep secrets out

A .dockerignore file keeps files out of the image. Most importantly, your .env file with secrets. Never bake API keys into an image. Anyone who can pull the image can read them. Build the image with a version tag, then run it, passing settings in at run time. Add a health endpoint, so the cloud platform can check that the container is alive.

```python
# .dockerignore
.env
.venv/
__pycache__/
.git/

docker build -t loan-ops-api:1.0 .
docker run -p 8000:8000 --env-file .env loan-ops-api:1.0
curl http://localhost:8000/health
```

> ('Never bake API keys into an image', '#fbbf24', 0)

### Docker tips

A few tips. Pin versions of the base image and your requirements, so builds are repeatable. Run one process per container. Read settings and secrets from the environment. Use docker compose to run the API and a local Postgres database together while developing. And scan images for known vulnerabilities before they ship. A bank's security team will ask.

- Pin versions: base image and requirements
- One process per container
- Settings and secrets come from the environment
- docker compose for local Postgres + API
- Scan images for vulnerabilities before shipping

### Worked example: docker compose for local dev

For local development, docker compose runs the whole stack with one command. The database service uses a Postgres image with the pgvector extension, ready for RAG. The API service builds from your Dockerfile, and reads its secrets from your local .env file. Notice the database host is simply db, the service name. Compose gives each service its own network name. Run docker compose up, and every developer gets an identical environment in minutes.

```python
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
```

### Health and readiness endpoints

Container platforms need a way to know your app is working. A health endpoint answers one question: is the process alive? A readiness endpoint checks dependencies, like the database, before the load balancer sends it traffic. Returning the app version is handy too. During a deployment, you can see exactly which version each container is running.

```python
@app.get("/health")
def health():
    return {"status": "ok"}                 # process is alive

@app.get("/ready")
def ready():
    db.execute("SELECT 1")                   # can reach the database
    return {"status": "ready", "version": APP_VERSION}
```

### Common mistakes

Here are the Docker mistakes that security reviews catch most often. Secrets baked into the image. Running as root inside the container. Tagging everything latest, so nobody knows which code is actually running. Tag images with the git commit instead. Huge images full of build tools, which are slow to ship and widen the attack surface. And no health check, so the platform can't detect a broken container.

| Mistake | Fix |
| --- | --- |
| Secrets in the image | .dockerignore + runtime env |
| Running as root | create and use an app user |
| Tag everything 'latest' | tag with the git commit SHA |
| Huge images | slim base, no build tools |
| No health check | /health and /ready endpoints |

### Image hygiene for banks

Banks add a few more requirements. Pin the base image, but rebuild regularly, so security patches actually reach production. Scan every image in CI, and block releases with critical vulnerabilities. Keep a software bill of materials, a list of everything inside the image. Security teams increasingly require one. And pull images only from approved registries, never random public ones.

- Pin the base image; rebuild regularly for patches
- Scan images in CI; block critical vulnerabilities
- Keep a software bill of materials (SBOM)
- Pull only from approved registries

### Multi-stage builds

A multi-stage build keeps the final image small and clean. The first stage, called build, prepares all the Python packages as wheel files. Any compilers or build tools stay in this stage. The second stage starts fresh from the slim image, and copies in only the finished wheels. It installs them, deletes the wheel files, copies your code, and runs as an unprivileged user. The result is smaller, faster to ship, and has fewer packages for security scanners to flag.

```python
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
```

### Quick check

**Which tag tells you exactly which code is running?**

- A. latest
- B. the git commit SHA
- C. prod
- D. v1

<details><summary>Answer</summary>

**B.** A commit SHA maps an image to exact source code.

</details>
