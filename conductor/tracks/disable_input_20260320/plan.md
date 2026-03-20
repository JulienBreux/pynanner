# Implementation Plan - Disable Input During Generation

This plan outlines the steps to prevent the user from modifying the prompt text area while an image generation request is active. It follows the TDD-based workflow defined in `conductor/workflow.md`.

## Phase 1: HTMX Configuration and CSS [checkpoint: 3f6b967]
- [x] Task: Update the `app/templates/index.html` to modify the form's `hx-disabled-elt` attribute to target both the submit button (`#generate-btn`) and the textarea (`#prompt`) simultaneously. (e.g., `hx-disabled-elt="#generate-btn, #prompt"`). [857401a]
- [x] Task: Add Tailwind CSS classes (`disabled:opacity-70 disabled:cursor-not-allowed disabled:bg-gray-100`) to the `#prompt` textarea to provide the required visual indication when disabled. [857401a]
- [x] Task: Ensure existing UI tests (if any) or manual verification confirms the disabled state correctly applies and reverts upon request completion without clearing the value. [857401a]
- [x] Task: Conductor - User Manual Verification 'Phase 1: HTMX Configuration and CSS' (Protocol in workflow.md)