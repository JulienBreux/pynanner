# Implementation Plan - Rebrand to PyNanner & Add Logo

This plan outlines the steps to rebrand the application from "pynanner" to "PyNanner", add the new provided logo, and set up the favicon. It follows the TDD-based workflow defined in `conductor/workflow.md`.

## Phase 1: Application Renaming [checkpoint: ecfde7a]
- [x] Task: Update the `README.md` to consistently refer to the application as `PyNanner`. [5e8d0bd]
- [x] Task: Update the HTML `<title>` tag in `app/templates/index.html` from `pynanner` to `PyNanner`. [f3b0dbf]
- [x] Task: Update the main UI header text (`<h1>`) in `app/templates/index.html` from `pynanner` to `PyNanner`. [f3b0dbf]
- [x] Task: Run existing tests to ensure changing text hasn't broken any test assertions. Update `tests/test_routes.py` and `tests/test_routes_generate.py` if they assert for specific text. [6c8d0f6]
- [x] Task: Conductor - User Manual Verification 'Phase 1: Application Renaming' (Protocol in workflow.md)

## Phase 2: Logo and Favicon Integration [checkpoint: 4497409]
- [x] Task: Copy the image file from `/Users/julienbreux/Downloads/Gemini_Generated_Image_ex1yapex1yapex1y.png` to `app/static/logo.png`. Create the `app/static` directory if it doesn't exist. [fbe72ea]
- [x] Task: Update the `app/templates/index.html` to include the `logo.png` image adjacent to the main `<h1>` header, styled appropriately (e.g., `h-10 w-10 inline-block align-middle mr-2`). [17f9c81]
- [x] Task: Update the `<head>` of `app/templates/index.html` to add `<link rel="icon" type="image/png" href="{{ url_for('static', filename='logo.png') }}">` for the favicon. [17f9c81]
- [x] Task: Conductor - User Manual Verification 'Phase 2: Logo and Favicon Integration' (Protocol in workflow.md)