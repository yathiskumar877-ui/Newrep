
FROM python:3.12.16-slim

WORKDIR /app

COPY Main.py .

CMD ["python", "Main.py"]
