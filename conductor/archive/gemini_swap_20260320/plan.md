# Implementation Plan - Change NANO_BANANA_KEY for GEMINI_API_KEY

This plan outlines the steps to refactor the codebase to use Google Gemini instead of Nano Banana. It follows the TDD-based workflow defined in `conductor/workflow.md`.

## Phase 1: Configuration & Environment Setup [checkpoint: b5d01de]
- [x] Task: Update environment configuration (`.env.example`, `app/__init__.py`) to expect `GEMINI_API_KEY` instead of `NANO_BANANA_KEY`. 9787e32
- [x] Task: Write Tests for configuration loading to ensure `GEMINI_API_KEY` is required and properly parsed. 6d66282
- [x] Task: Conductor - User Manual Verification 'Phase 1: Configuration & Environment Setup' (Protocol in workflow.md) b5d01de

## Phase 2: Gemini API Integration [checkpoint: 1274ea9]
- [x] Task: Add any necessary dependencies for Google Gemini (e.g., `google-generativeai`). 65fe2b8
- [x] Task: Write Tests for the new Gemini API client integration. 503d667
- [x] Task: Implement the Gemini API client to handle prompt submissions and image generation responses. 3854abc
- [x] Task: Conductor - User Manual Verification 'Phase 2: Gemini API Integration' (Protocol in workflow.md) 1274ea9

## Phase 3: Flask Endpoint Refactoring [checkpoint: 5fd08ee]
- [x] Task: Write Tests for the updated Flask image generation endpoint. 5e2a278
- [x] Task: Refactor the Flask endpoint to remove Nano Banana logic and use the new Gemini API client, ensuring the response matches what the current UI expects. 5e2a278
- [x] Task: Clean up and remove any dead Nano Banana code or references. 5e2a278
- [x] Task: Conductor - User Manual Verification 'Phase 3: Flask Endpoint Refactoring' (Protocol in workflow.md) 5fd08ee