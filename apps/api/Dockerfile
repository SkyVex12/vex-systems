FROM python:3.11-slim

WORKDIR /app

# System deps (optional for docx/pdf tooling if needed)
RUN apt-get update && apt-get install -y --no-install-recommends \
    libmagic1 \
  && rm -rf /var/lib/apt/lists/*

COPY requirements_server.txt /app/requirements_server.txt
RUN pip install --no-cache-dir -r /app/requirements_server.txt

COPY src /app/src
COPY templates /app/templates
COPY .env.example /app/.env.example

ENV PYTHONPATH=/app

EXPOSE 8000
CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]
