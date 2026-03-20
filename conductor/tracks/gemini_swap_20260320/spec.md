# Specification - Change NANO_BANANA_KEY for GEMINI_API_KEY

## Overview
This track replaces the application's underlying image generation API. We are transitioning from the Nano Banana API to the Google Gemini API (specifically targeting Gemini 3 or equivalent image generation endpoints). The primary driver for this is swapping out the `NANO_BANANA_KEY` for `GEMINI_API_KEY` in our environment and completely updating the backend logic to perform a full API swap, while keeping the current frontend UI text unchanged.

## User Stories
- **API Backend Swap**: As a developer/administrator, I want the application to use Google Gemini for image generation so that it relies on a more robust and widely supported API ecosystem.
- **Maintain Current UX**: As an end user, I want the UI to remain exactly as I am used to, with no branding changes at this stage, so that my experience remains uninterrupted.

## Functional Requirements
- **Environment Variable Update**: Rename the `NANO_BANANA_KEY` environment variable requirement to `GEMINI_API_KEY` across all configurations (e.g., `.env`, Dockerfile, Flask Config).
- **Backend API Integration**: Completely remove the Nano Banana API client code. Replace it with the Google Gemini API client code configured to use the `GEMINI_API_KEY`.
- **Image Generation Endpoint**: Update the Flask endpoint that handles image generation to correctly format prompts for Gemini and parse Gemini's image generation responses to be served to the frontend.

## Non-Functional Requirements
- **Security**: The `GEMINI_API_KEY` must be securely loaded from the environment and never exposed to the frontend or checked into version control.
- **Backward Compatibility (UI)**: The frontend should not require changes; the backend must return image data in the format expected by the current HTMX views.

## Acceptance Criteria
- [ ] Application starts successfully with `GEMINI_API_KEY` defined in the environment.
- [ ] Application warns or fails gracefully if `GEMINI_API_KEY` is missing.
- [ ] Submitting a prompt via the UI successfully generates an image using the Google Gemini API.
- [ ] Automated tests for the configuration and the new Gemini API client are written and pass (Coverage > 80%).
- [ ] No Nano Banana terminology remains in the backend logic or configuration files.
- [ ] The user interface (text and HTML/CSS) remains unchanged.

## Out of Scope
- Updating the frontend UI branding to say "Gemini" instead of "Nano Banana".
- Adding new complex features to the prompt input (e.g., negative prompts, aspect ratio sliders) unless required by the basic Gemini API.