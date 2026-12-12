
FROM python:3.12.16-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY Main.py .

CMD ["sh", "-c", "gunicorn --bind 0.0.0.0:${PORT:-10000} Main:app"]

