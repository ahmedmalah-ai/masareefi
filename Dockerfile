FROM python:3.12-slim
WORKDIR /app
COPY app.py index.html manifest.webmanifest masareefi-180.png masareefi-192.png masareefi-512.png ./
CMD ["python", "app.py"]
