# Application image (IM2): multi-stage, runs as a non-root user.
# The base image is pinned by digest; Dependabot proposes new digests.
# Stage 1 installs the dependencies into a virtual environment.
FROM python:3.12-slim-trixie@sha256:5b5fe805d367f8f5a359ded6ab2652b7f9a206453ee6ee789c0045ba6ec15016 AS build
WORKDIR /app
RUN python -m venv /venv
COPY backend/requirements.txt .
RUN /venv/bin/pip install --no-cache-dir -r requirements.txt

# Stage 2 copies only the environment and the code: no pip cache, no build tools.
FROM python:3.12-slim-trixie@sha256:5b5fe805d367f8f5a359ded6ab2652b7f9a206453ee6ee789c0045ba6ec15016
# Security updates for the Debian packages of the base image: the first Trivy scan found 9 HIGH findings
# (glibc, OpenSSL, zstd) that already had fixed versions.
RUN apt-get update && apt-get upgrade -y --no-install-recommends && rm -rf /var/lib/apt/lists/* \
    && useradd --create-home --uid 10001 app
WORKDIR /app
COPY --from=build /venv /venv
COPY backend/app ./app
USER app
EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=3s CMD ["/venv/bin/python", "-c", "import urllib.request; urllib.request.urlopen('http://localhost:8000/health')"]
CMD ["/venv/bin/uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
