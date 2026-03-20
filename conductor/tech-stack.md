# Tech Stack

## Programming Language
- **Python**: The core logic will be implemented in Python, using `uv` for efficient dependency management and package resolution.

## Backend Framework
- **Flask**: We will use Flask as our lightweight and flexible web framework for serving the application and managing API endpoints.

## Frontend Technology
- **HTMX + Tailwind CSS**: The web UI will be built with a server-side focus using HTMX for dynamic interactions and Tailwind CSS for rapid, utility-first styling. This keeps the frontend simple and easy to maintain while providing a modern experience.

## State Management
- **No Database (Local Only)**: For simplicity, the application will not use a persistent database. Any necessary state will be managed locally through environment variables or transient memory.

## Deployment Strategy
- **Docker (Multi-stage)**: A optimized, multi-stage Dockerfile will be provided to ensure a small image size and reproducible deployment.
- **Production Ready Config**: The configuration will include necessary components for production readiness, such as health checks and structured logging.
- **Cloud Run Compatible**: The application is designed to be easily deployable to Google Cloud Run, taking advantage of its serverless capabilities.
