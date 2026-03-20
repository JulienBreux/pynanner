# Use the official Python image.
# https://hub.docker.com/_/python
FROM python:3.12-slim-bookworm AS builder

# Install uv.
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app

# Enable bytecode compilation
ENV UV_COMPILE_BYTECODE=1
# Copy dependencies files
COPY pyproject.toml uv.lock ./
# Install dependencies into a new virtual environment
RUN uv sync --frozen --no-dev

# Final stage
FROM python:3.12-slim-bookworm

WORKDIR /app

# Copy the virtual environment from the builder
COPY --from=builder /app/.venv /app/.venv

# Copy the application code
COPY app/ ./app/
COPY run.py ./

# Expose port 5000 (Flask default) or 8080 (Cloud Run)
EXPOSE 8080

# Ensure the virtual environment is on the path
ENV PATH="/app/.venv/bin:$PATH"

# Run the web service on container startup using Gunicorn
# Using gunicorn as the production WSGI server
RUN pip install gunicorn
CMD ["gunicorn", "--bind", "0.0.0.0:8080", "--workers", "1", "--threads", "8", "--timeout", "0", "run:app"]
