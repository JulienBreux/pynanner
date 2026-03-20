# Specification - Build core pynanner image generation functionality

## Overview
This track focuses on building the core functionality of **pynanner**, a Python-based web application for generating images using the Nano Banana API. The goal is to deliver a functional MVP that allows users to submit prompts via a sleek web UI and view the results, all within a containerized environment.

## User Stories
- **Submit Prompt**: As a user, I want to submit a text prompt to generate an image.
- **View Result**: As a user, I want to see the generated image on the same page.
- **Status Indication**: As a user, I want to know if my prompt is being processed.

## Key Features
- **Flask Backend**: A Python web server to handle requests and communicate with Nano Banana.
- **HTMX Frontend**: A dynamic, server-driven UI using HTMX for seamless updates without full page reloads.
- **Tailwind CSS Styling**: A modern, playful, and vibrant design using utility-first CSS.
- **Nano Banana Integration**: Integration with the Nano Banana API for image generation.
- **Dockerized Environment**: A multi-stage Dockerfile for easy deployment and consistent environments.

## Technical Constraints
- **Language**: Python (managed by `uv`).
- **Backend**: Flask.
- **Frontend**: HTMX + Tailwind CSS.
- **API**: Nano Banana (requires an environment-variable-based security key).
- **Deployment**: Docker (multi-stage).

## Non-functional Requirements
- **Responsiveness**: The UI must be fast and provide immediate feedback.
- **Startup Time**: The containerized application must start quickly.
- **Image Size**: The Docker image should be optimized for a minimal footprint.
