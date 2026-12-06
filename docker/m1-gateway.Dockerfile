FROM python:3.11-slim AS builder
WORKDIR /app
COPY requirements.txt .
RUN python -m venv /opt/venv && /opt/venv/bin/pip install --no-cache-dir -r requirements.txt
FROM python:3.11-slim
RUN apt-get update && apt-get upgrade -y --no-install-recommends && rm -rf /var/lib/apt/lists/* && /usr/local/bin/pip install --no-cache-dir --upgrade "setuptools>=84" "wheel>=0.46.2" "jaraco.context>=6.1.0"
ENV PATH="/opt/venv/bin:$PATH" PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PYTHONPATH=/app:/app/services
WORKDIR /app
COPY --from=builder /opt/venv /opt/venv
RUN /opt/venv/bin/pip install --no-cache-dir --upgrade "setuptools>=84" "wheel>=0.46.2"
RUN useradd --create-home --uid 10001 appuser
COPY services /app/services
COPY alembic /app/alembic
COPY alembic.ini /app/alembic.ini
USER appuser
WORKDIR /app
EXPOSE 8000
HEALTHCHECK --interval=10s --timeout=3s --retries=5 CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health')"
CMD ["uvicorn", "services.m1_gateway.main:app", "--host", "0.0.0.0", "--port", "8000"]
