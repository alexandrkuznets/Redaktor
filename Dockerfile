FROM python:3.12-slim

WORKDIR /Redaktor

COPY requirements.txt .

RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

COPY . .

RUN useradd --create-home --shell /bin/bash appuser && \
    chown -R appuser:appuser /Redaktor

USER appuser

ENTRYPOINT ["python", "main.py"]