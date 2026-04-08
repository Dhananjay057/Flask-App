FROM python:3.10-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copy project files
COPY . .

# Install Python dependencies
RUN pip install --no-cache-dir -e .

# Default to backend, can be overridden
ENV FLASK_APP=backend/app.py

EXPOSE 5000 9000

CMD ["python", "-m", "flask", "run", "--host=0.0.0.0"]
