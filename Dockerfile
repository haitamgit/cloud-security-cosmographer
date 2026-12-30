FROM python:3.12.13-slim
WORKDIR /app
COPY app.py base.py ./
RUN mkdir -p /data && chown 10001:10001 /data
USER 10001:10001
ENV PORT=8103 BIND_ADDRESS=0.0.0.0 PYTHONUNBUFFERED=1

EXPOSE 8103
HEALTHCHECK --interval=30s --timeout=3s CMD ["python", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8103/health', timeout=2).close()"]
CMD ["python", "app.py"]
