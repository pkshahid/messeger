# ---------------------------
# 1) BASE STAGE - BUILD DEPENDENCIES
# ---------------------------
FROM python:3.12 AS builder

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Install OS packages required for psycopg2 + Pillow + system deps
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    libpq-dev \
    gcc \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies into a wheel directory
COPY requirments.txt .
RUN pip wheel --no-cache-dir --wheel-dir=/app/wheels -r requirments.txt



# ---------------------------
# 2) FINAL RUNTIME IMAGE
# ---------------------------
FROM python:3.12

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    DJANGO_SETTINGS_MODULE=messeger.settings \
    PATH="/home/appuser/.local/bin:${PATH}"

WORKDIR /app

# Install lightweight system dependencies needed at runtime
RUN apt-get update && apt-get install -y --no-install-recommends \
    libpq5 netcat-openbsd \
    && rm -rf /var/lib/apt/lists/*

# Create non-root user
RUN useradd -ms /bin/bash appuser
USER appuser

# Copy built wheels from builder
COPY --from=builder /app/wheels /wheels
RUN pip install --no-cache /wheels/*

# Copy application code
COPY --chown=appuser:appuser . .

# Collect static files (optional)
# RUN python manage.py collectstatic --noinput || true
# COPY docker-entrypoint.sh /app/docker-entrypoint.sh
RUN chmod +x /app/docker_entrypoint.sh


EXPOSE 8000

ENTRYPOINT ["/app/docker_entrypoint.sh"]
# Run Daphne ASGI server
# CMD ["daphne", "-b", "0.0.0.0", "-p", "8000", "messeger.asgi:application"]

