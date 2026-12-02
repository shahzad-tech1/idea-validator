FROM python:3.11-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PYTHONPATH=/app:/app/services
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
RUN useradd --create-home --uid 10001 appuser
COPY services /app/services
COPY config /app/config
USER appuser
WORKDIR /app/services/m11_verdict
EXPOSE 8011
HEALTHCHECK --interval=10s --timeout=3s --retries=5 CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8011/health')"
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8011"]
