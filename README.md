# LERA Landing

Minimal landing page that redirects traffic to Telegram.

## Build format (Dockhost recipe style)

This repository is configured in the same style as Dockhost Python examples.

### Dockerfile (root)
The root `Dockerfile` follows the recipe pattern:
- `FROM python:3.9`
- `WORKDIR /app`
- `COPY requirements.txt`
- `RUN pip install ...`
- `COPY . /app`
- `CMD ["python", "main.py"]`

## How to build the project

### Local Docker build/run

```bash
docker build -t lera-landing .
docker run --rm -p 8080:8080 -e PORT=8080 lera-landing
```

Then open:
- `http://localhost:8080` — main page
- `http://localhost:8080/healthz` — health check

### Dockhost build/run
1. Push this repository with `Dockerfile` in the root.
2. In Dockhost connect Git repository.
3. Ensure the platform builds the branch that contains this `Dockerfile`.
4. Start container (entrypoint is already defined by `CMD ["python", "main.py"]`).

If logs show `open Dockerfile: no such file or directory`, Dockhost is building a different branch/commit where `Dockerfile` is missing.
