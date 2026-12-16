# Application image (IM2): multi-stage, runs as a non-root user.
# Stage 1 installs the dependencies into a virtual environment.
FROM python:3.12-slim-trixie AS build
WORKDIR /app
RUN python -m venv /venv
COPY backend/requirements.txt .
RUN /venv/bin/pip install --no-cache-dir -r requirements.txt

# Stage 2 copies only the environment and the code: no pip cache, no build tools.
FROM python:3.12-slim-trixie
RUN useradd --create-home --uid 10001 app
WORKDIR /app
COPY --from=build /venv /venv
COPY backend/app ./app
USER app
EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=3s CMD ["/venv/bin/python", "-c", "import urllib.request; urllib.request.urlopen('http://localhost:8000/health')"]
CMD ["/venv/bin/uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
