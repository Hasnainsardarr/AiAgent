FROM python:3.11-slim

WORKDIR /app

# Avoid creating .pyc files and ensure unbuffered stdout/stderr
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Install Python dependencies first for better layer caching
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# Copy the whole project into the image
COPY . .

# Default command is overridden by docker-run.sh
CMD ["python", "agent.py", "problems/002"] 