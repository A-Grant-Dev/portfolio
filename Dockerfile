# ===== Stage 1: Tailwind CSS Build =====
FROM node:22-alpine AS tailwind
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci
COPY static/css/main.css static/css/main.css
RUN npx @tailwindcss/cli -i static/css/main.css -o static/css/tailwind.css

# ===== Stage 2: Python Build & Runtime =====
FROM python:3.13-slim

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    DJANGO_SETTINGS_MODULE=config.settings

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Set work directory
WORKDIR /app

# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY . .

# Copy compiled Tailwind CSS from stage 1
COPY --from=tailwind /app/static/css/tailwind.css static/css/tailwind.css

# Collect static files
RUN python manage.py collectstatic --noinput

# Expose port
EXPOSE 8000

# Run Gunicorn
CMD ["gunicorn", "config.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "4", "--timeout", "120"]
