# syntax=docker/dockerfile:1

FROM python:3.12-slim AS base

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app

# System deps for Pillow
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    libjpeg-dev zlib1g-dev \
    && rm -rf /var/lib/apt/lists/*

# Install Python deps first for better layer caching
COPY requirements.txt ./
RUN pip install --upgrade pip && pip install -r requirements.txt gunicorn whitenoise

# Copy project
COPY . .

# Collect static files
ENV DJANGO_SETTINGS_MODULE=taskboard.settings \
    DJANGO_DEBUG=False
RUN python manage.py collectstatic --noinput

# App port
EXPOSE 8000

# Runtime env (override via -e)
ENV DJANGO_ALLOWED_HOSTS="*"

# Start via Gunicorn
CMD ["gunicorn", "taskboard.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "3"]
