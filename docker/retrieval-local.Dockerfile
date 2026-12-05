# Reuse an already built runtime; override RETRIEVAL_BASE for another local build.
ARG RETRIEVAL_BASE=scd-local-demo-m6-knowledge-base:latest
FROM ${RETRIEVAL_BASE}
USER root
RUN mkdir -p /data/knowledge && chown 10001:10001 /data/knowledge
RUN /opt/venv/bin/pip install --no-cache-dir 'onnxruntime>=1.20,<2' 'tokenizers>=0.20,<1'
COPY services /app/services
USER appuser
