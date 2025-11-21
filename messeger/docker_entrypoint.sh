#!/usr/bin/env bash
set -e

echo "🚀 Starting Django container..."

# Wait for Postgres
echo "⏳ Waiting for PostgreSQL to be ready..."
until nc -z "$DB_HOST" "$DB_PORT"; do
  echo "Postgres is unavailable - sleeping"
  sleep 2
done

echo "PostgreSQL is up!"

# Run Django migrations
echo "📦 Applying database migrations..."
python manage.py migrate --noinput

# Collect static files
echo "🎨 Collecting static files..."
python manage.py collectstatic --noinput

# Optional: Create Superuser if not exists
if [[ $DJANGO_SUPERUSER_USERNAME && $DJANGO_SUPERUSER_PASSWORD ]]; then
  echo "👑 Creating Django superuser..."
  python manage.py shell <<EOF
from django.contrib.auth import get_user_model
User = get_user_model()
if not User.objects.filter(username="$DJANGO_SUPERUSER_USERNAME").exists():
    User.objects.create_superuser("$DJANGO_SUPERUSER_USERNAME", "$DJANGO_SUPERUSER_EMAIL", "$DJANGO_SUPERUSER_PASSWORD")
EOF
else
  echo "Skipping superuser creation. ENV not set."
fi

echo "🚀 Starting Gunicorn (Uvicorn Worker)..."
# exec gunicorn core.asgi:application \
#     -k uvicorn.workers.UvicornWorker \
#     --workers 4 \
#     --bind 0.0.0.0:8000


exec daphne -b 0.0.0.0 -p 8000 messeger.asgi:application
