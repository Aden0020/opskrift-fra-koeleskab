FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN mkdir -p /app/data

# Overskrives af docker-compose.yml for frontend-servicen.
CMD ["python", "run.py"]
