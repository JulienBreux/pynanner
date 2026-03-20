# Specification - Disable Input During Generation

## Overview
This track addresses a UX issue where the main prompt text area remains active while an image is being generated. To prevent users from accidentally modifying the prompt mid-flight or attempting to submit concurrent requests that might confuse the state, the text area will be disabled during the HTMX request lifecycle.

## User Stories
- **Prevent Modification**: As a user, I want the input field to be disabled while my image is generating so I don't accidentally change the prompt text or submit another request before the first one finishes.
- **Visual Clarity**: As a user, I want a clear visual indication (dimmed background, disabled cursor) that the input field is temporarily locked.
- **Maintain Context**: As a user, I want my prompt to remain in the input field after the generation completes so I can easily make minor tweaks and generate another variation.

## Functional Requirements
- **Disable Input**: The `#prompt` textarea must be disabled when the form is submitted.
- **Enable Input**: The `#prompt` textarea must be re-enabled when the HTMX request completes (either successfully or with an error).
- **Keep Value**: The text inside the `#prompt` textarea must not be cleared after the request; it should retain the user's input.
- **Implementation**: Leverage HTMX's built-in `hx-disabled-elt` attribute or HTMX events (`htmx:beforeRequest`, `htmx:afterRequest`) to manage the disabled state cleanly without complex custom JavaScript.

## Non-Functional Requirements
- **Styling**: The disabled state must leverage Tailwind CSS classes (e.g., via the `disabled:` modifier) to ensure the textarea appears dimmed with a `not-allowed` cursor, matching the styling of the disabled submit button.

## Acceptance Criteria
- [ ] Submitting a prompt visibly disables the textarea (dimmed, no text entry allowed).
- [ ] While the "Generating..." indicator is visible, the textarea remains disabled.
- [ ] When the generated image appears (or an error is shown), the textarea is re-enabled.
- [ ] The original prompt text remains in the textarea after generation.
- [ ] The submit button continues to be disabled during generation (existing behavior).

## Out of Scope
- Adding a "Clear" button to manually clear the prompt.
- Debouncing the input field (since submission relies on button click, not keystrokes).