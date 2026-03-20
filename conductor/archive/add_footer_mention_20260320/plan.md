# Implementation Plan - Add Footer Mention

This plan outlines the steps to introduce a fixed footer attribution that can be toggled via an environment variable. It follows the TDD-based workflow defined in `conductor/workflow.md`.

## Phase 1: Backend Configuration and Logic [checkpoint: 2267bd2]
- [x] Task: Update the `app/__init__.py` or `run.py` to ensure `HIDE_FOOTER_MENTION` is loaded from the environment (typically automatically via `python-dotenv`). [c4b01c5]
- [x] Task: Update the `app/routes.py` `/` (index) endpoint to read `HIDE_FOOTER_MENTION` from the environment or Flask config. Parse it as a boolean (true if it equals `true`, `1`, `yes`, etc.). [06e030d]
- [x] Task: Pass a variable (e.g., `show_footer`) to the `index.html` template when rendering. [06e030d]
- [x] Task: Write tests in `tests/test_routes.py` to verify the root endpoint passes the correct `show_footer` variable based on the mocked environment. [f39e6fa]
- [x] Task: Conductor - User Manual Verification 'Phase 1: Backend Configuration and Logic' (Protocol in workflow.md)

## Phase 2: Frontend Footer Template [checkpoint: 1990dea]
- [x] Task: Update the `app/templates/index.html` to conditionally render a `<div>` containing the link `<a href="https://github.com/JulienBreux/pynanner" target="_blank" rel="noopener noreferrer">With <3 Julien Breux</a>` at the bottom right. [f3ba1b4]
- [x] Task: Apply Tailwind CSS classes (`fixed bottom-2 right-2 text-xs text-gray-400 hover:text-gray-600 transition-colors`) to the footer. [f3ba1b4]
- [x] Task: Add or update HTML structural tests in `tests/test_routes.py` or `tests/test_ui_form.py` to ensure the HTML contains or omits the link text depending on the configuration. [f39e6fa]
- [x] Task: Conductor - User Manual Verification 'Phase 2: Frontend Footer Template' (Protocol in workflow.md)