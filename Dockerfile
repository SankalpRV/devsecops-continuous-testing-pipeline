# Step 1: Use minimal, official Python base image
FROM python:3.10-slim

# Step 2: Set environment variables to optimize Python for containers
# Prevents Python from writing .pyc files to disk and enables unbuffered logging
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=5000

# Step 3: Create a dedicated, unprivileged non-root system user
RUN useradd -u 10001 --create-home --shell /bin/bash appuser

# Step 4: Set the working directory inside the container
WORKDIR /app

# Step 5: Copy dependency specifications and install packages
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Step 6: Copy application source code and adjust ownership to appuser
COPY app.py .
RUN chown -R appuser:appuser /app

# Step 7: Switch from root to unprivileged appuser
USER appuser

# Step 8: Expose application port
EXPOSE 5000

# Step 9: Run application using production WSGI server (Gunicorn)
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "2", "--timeout", "30", "app:app"]
