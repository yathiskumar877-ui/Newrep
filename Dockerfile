
FROM python:3.12.16-slim

WORKDIR /app

COPY main.py .

CMD ["python", "main.py"]
