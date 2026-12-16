FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

RUN apt-get update \
    && apt-get install -y --no-install-recommends build-essential pkg-config default-libmysqlclient-dev \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY requirements.txt ./requirements.txt
COPY backend/requirements.txt ./backend/requirements.txt
RUN python -m pip install --upgrade pip \
    && python -m pip install -r requirements.txt

COPY . .
RUN useradd --system --create-home --shell /usr/sbin/nologin app \
    && mkdir -p /app/backend/media /app/backend/staticfiles \
    && chown -R app:app /app

USER app
WORKDIR /app/backend
EXPOSE 8000

CMD ["sh", "-c", "python manage.py collectstatic --noinput && exec python -m gunicorn core.wsgi:application --bind 0.0.0.0:${PORT:-8000}"]
