# === file: Dockerfile ===
# Use latest stable Python image
FROM python:3.11-slim

# Install system dependencies (MT5 requires some Windows-specific things, 
# but we can use this for the strategy logic and backtesting)
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# Copy requirements and install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code
COPY . .

# Environment variables
ENV PYTHONUNBUFFERED=1

# Run the application
CMD ["python", "main.py", "--mode", "live"]
