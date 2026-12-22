FROM python:3.10-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=5000

RUN useradd -u 10001 --create-home --shell /bin/bash appuser

WORKDIR /app

COPY requirements.txt .

# Install dependencies and then immediately uninstall setuptools to eliminate CVEs
RUN pip install --no-cache-dir -r requirements.txt && \
    pip uninstall -y setuptools

COPY app.py .
RUN chown -R appuser:appuser /app

USER appuser

EXPOSE 5000

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "2", "--timeout", "30", "app:app"]
