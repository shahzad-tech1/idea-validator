FROM python:3.11-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PYTHONPATH=/app:/app/services
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
RUN useradd --create-home --uid 10001 appuser
COPY services /app/services
USER appuser
WORKDIR /app/services/m6-knowledge-base
EXPOSE 8005
HEALTHCHECK --interval=10s --timeout=3s --retries=5 CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8005/health')"
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8005"]
