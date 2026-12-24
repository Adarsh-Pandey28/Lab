FROM python:3.12-slim

# Prevent Python from writing .pyc files and buffer stdout/stderr for docker logs
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=8080

WORKDIR /app

# Create a non-root user for better container security
RUN useradd --create-home --shell /bin/bash appuser

COPY app/ ./app/

USER appuser

EXPOSE 8080

HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8080/health')" || exit 1

CMD ["python", "app/server.py"]
