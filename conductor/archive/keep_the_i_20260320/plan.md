# Implementation Plan - Keep the image generated history in current page. No need database.

This plan outlines the steps to update the frontend to maintain a DOM-only history of generated images using HTMX. It follows the TDD-based workflow defined in `conductor/workflow.md`.

## Phase 1: Update Frontend Layout & Tests [checkpoint: fea241a]
- [x] Task: Write Tests for the `/generate` endpoint to ensure it returns HTMX out-of-band swaps (`hx-swap-oob`) for both the hero image and the history container. [52c5557]
- [x] Task: Update `app/templates/index.html` to include a structured placeholder for the "Hero" image and a separate container below it for the "History Carousel". [cdf3c5d]
- [x] Task: Conductor - User Manual Verification 'Phase 1: Update Frontend Layout & Tests' (Protocol in workflow.md)

## Phase 2: Implement HTMX Out-of-Band Swaps [checkpoint: 1fbff85]
- [x] Task: Update the `app/routes.py` `/generate` endpoint to return a compound HTML response: the new hero image AND an `hx-swap-oob="afterbegin"` block for the history list containing the generated image and the original prompt. [f57f4da]
- [x] Task: Verify the styling (Tailwind CSS) of the history items so they form a responsive, smaller carousel-like list. [f57f4da]
- [x] Task: Conductor - User Manual Verification 'Phase 2: Implement HTMX Out-of-Band Swaps' (Protocol in workflow.md)