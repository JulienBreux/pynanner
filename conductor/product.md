# Initial Concept
A Python application (using uv) with a web UI. This application sets up an interface that allows prompting for images using Google Gemini. The security key for Google Gemini is passed as an environment variable when launching the application.
Also create the associated Dockerfile.

# Product Definition

## Overview
This project, **PyNanner**, is a Python application built with a modern web UI. It provides an intuitive interface for prompting image generation using Google Gemini. The application is designed for ease of use and efficient deployment, utilizing `uv` for package management and Docker for containerization.
## Target Users
- **End Users**: Individuals seeking a simple and accessible web-based tool for interacting with Google Gemini.

## Core Features
- **Basic Prompting**: A straightforward text input field that allows users to submit prompts for image generation. The interface prevents concurrent submissions or accidental prompt modifications by locking the input field during generation.
- **Google Gemini Integration**: Securely communicates with the Google Gemini API using an environment-provided security key (`GEMINI_API_KEY`).
- **Session History**: Maintains a temporary history of generated images and their prompts within the browser session, allowing users to review and compare their past creations.
- **Image Actions**: Easily save generated images to your device or copy them directly to your clipboard for quick sharing.
- **Attribution**: Features a subtle, toggleable footer attribution linking back to the open-source repository.
- **CI/CD**: Automated GitHub Actions workflows ensure robust building and seamless publishing of Docker images to the GitHub Container Registry.
- **Dockerized Deployment**: Includes a Dockerfile for easy, reproducible setup and deployment.

## User Experience
- **Sleek/Modern**: The interface will prioritize a contemporary, visually appealing design that is both functional and delightful to use.

## Success Metrics
- **High Performance**: Rapid response times and reliable image generation.
- **Ease of Use**: A seamless setup process and a user-friendly interface.
- **User Satisfaction**: Positive feedback on the overall experience and utility of the tool.