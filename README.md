<p align="center">
  <img src="app/static/logo.png" width="128" alt="PyNanner Logo">
</p>

# PyNanner

A modern, fast, and lightweight web application to interact with Google Gemini for image generation.

## Features

- **Simple Interface**: A clean, focused UI for prompting.
- **Fast Generation**: Leverages the official Google GenAI SDK.
- **Session History**: Easily review your previously generated images.
- **Image Actions**: Save or copy images directly from the interface.
- **Docker Ready**: Easy to deploy anywhere.

## Screenshots & Examples

*(Screenshots of the application will be placed here)*

## Prerequisites

- Python 3.12+
- [uv](https://github.com/astral-sh/uv) (for dependency management)
- A Google Gemini API Key

## Setup

1. Clone the repository.
2. Install dependencies using uv:
   ```bash
   uv sync
   ```
3. Copy the environment template and add your API key:
   ```bash
   cp .env.example .env
   ```
   Edit `.env` and set `GEMINI_API_KEY=your_actual_key_here`.

## Running the Application

### Development (Local)

Run the Flask application directly:

```bash
uv run run.py
```

The application will be available at `http://localhost:5000`.

### Production (Docker)

Build and run the Docker container:

```bash
docker build -t pynanner .
docker run -p 5000:5000 --env-file .env pynanner
```

## Contributing

We welcome contributions! To contribute:

1. **Fork** the repository.
2. **Create** a new branch for your feature or bugfix (`git checkout -b feature/my-new-feature`).
3. **Commit** your changes (`git commit -m 'Add some feature'`).
4. **Push** to the branch (`git push origin feature/my-new-feature`).
5. **Open a Pull Request**.

## License

This project is licensed under the MIT License.