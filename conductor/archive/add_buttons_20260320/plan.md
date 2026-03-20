# Implementation Plan - Add Save and Copy Buttons

This plan outlines the steps to introduce "Save" and "Copy to Clipboard" buttons to all generated images within the pynanner application. It follows the TDD-based workflow defined in `conductor/workflow.md`.

## Phase 1: Frontend Structure & Buttons [checkpoint: 96b3124]
- [x] Task: Update the `app/templates/index.html` to include reusable markup for "Save" and "Copy" buttons within the `#image-container` placeholder. [dad5c4c]
- [x] Task: Update the `app/routes.py` `/generate` endpoint to include the "Save" and "Copy" buttons (with appropriate `data-prompt` attributes for filenames) in both the hero image and history item HTML blocks. [dad5c4c]
- [x] Task: Update tests in `tests/test_routes_generate.py` to ensure the HTML responses contain the new button elements and data attributes. [dad5c4c]
- [x] Task: Conductor - User Manual Verification 'Phase 1: Frontend Structure & Buttons' (Protocol in workflow.md)

## Phase 2: Client-side Logic (JavaScript) [checkpoint: 0187e36]
- [x] Task: Create a new static JavaScript file (e.g., `app/static/js/image-actions.js`) or add an inline `<script>` to `app/templates/index.html` to handle the click events for "Save" and "Copy" buttons using event delegation. [7c32a58]
- [x] Task: Implement the "Save" logic: fetching the image source, creating a blob, and triggering a download with the format `{prompt}-{timestamp}.png`. [7c32a58]
- [x] Task: Implement the "Copy" logic: using the `navigator.clipboard.write` API to copy the image blob to the clipboard. [7c32a58]
- [x] Task: Implement the "Visual Feedback" logic: temporarily swapping the button icon SVG to a checkmark for 2 seconds on success. [7c32a58]
- [x] Task: Conductor - User Manual Verification 'Phase 2: Client-side Logic (JavaScript)' (Protocol in workflow.md)