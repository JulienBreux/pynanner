# Specification - Rebrand to PyNanner & Add Logo

## Overview
This track focuses on rebranding the application from "pynanner" to "PyNanner", adopting a new provided image as the official logo, and configuring that image to serve as the site's favicon.

## User Stories
- **Brand Consistency**: As a user, I want the application to be consistently named "PyNanner" across all touchpoints (UI, documentation) to present a polished brand.
- **Visual Identity**: As a user, I want to see the new logo in the application header to quickly recognize the app.
- **Favicon**: As a user, I want to see the application's logo in my browser tab to easily identify it among other open tabs.

## Functional Requirements
- **Renaming**: Replace all instances of the string `pynanner` with `PyNanner` throughout the project, including `README.md`, HTML templates, page `<title>`, and internal documentation/configuration where appropriate.
- **Logo Integration**:
  - Copy the provided image from `/Users/julienbreux/Downloads/Gemini_Generated_Image_ex1yapex1yapex1y.png` into the `app/static/` directory (e.g., as `app/static/logo.png`).
  - Update `app/templates/index.html` to display the logo next to the main `PyNanner` header text.
- **Favicon Integration**:
  - Update the `<head>` of `app/templates/index.html` to reference the copied PNG logo as the site's shortcut icon/favicon.

## Non-Functional Requirements
- **Styling**: The logo in the header must be appropriately sized (e.g., using Tailwind's `h-10 w-10` or similar) so it aligns well with the text and doesn't overwhelm the layout.
- **Image Serving**: The Flask application must correctly serve the static image file.

## Acceptance Criteria
- [ ] The string "pynanner" is updated to "PyNanner" across the codebase (UI, Title, README).
- [ ] The provided image is stored in the project's static folder.
- [ ] The image is displayed adjacent to the header text in the main UI.
- [ ] The image is linked as a favicon in the HTML head.
- [ ] The app successfully runs and displays the new branding without broken image links.

## Out of Scope
- Redesigning the entire UI layout beyond adding the logo.
- Converting the PNG image to an `.ico` format (using the PNG directly is approved).