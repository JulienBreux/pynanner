# Specification - Add Save and Copy Buttons

## Overview
This track introduces "Save" and "Copy to Clipboard" buttons to all generated images within the pynanner application. Users will be able to easily download their generated images locally or copy them directly to their clipboard for quick sharing, enhancing the overall utility of the tool.

## User Stories
- **Save Image**: As a user, I want a "Save" button on my generated images so I can download them to my device with a descriptive filename based on my prompt.
- **Copy Image**: As a user, I want a "Copy" button on my generated images so I can easily paste the image into other applications without downloading it first.
- **Action Feedback**: As a user, I want to see a clear visual confirmation (like a checkmark) when I successfully copy or save an image.

## Functional Requirements
- **Button Locations**: The "Save" and "Copy" buttons must be overlaid or positioned adjacent to both the main "Hero" image and all images in the "Previous Generations" history carousel.
- **Save Functionality**: Clicking "Save" must trigger a browser download of the image. The default filename must be formatted as `{truncated-prompt}-{timestamp}.png` (e.g., `futuristic-city-1678...png`).
- **Copy Functionality**: Clicking "Copy" must use the Clipboard API to copy the image data (blob) to the user's system clipboard.
- **Visual Feedback**: Upon a successful save or copy action, the clicked button's icon must temporarily change (e.g., to a checkmark) for a few seconds before reverting to its original state.
- **Implementation**: The logic should be implemented using vanilla JavaScript to handle the DOM interactions and Clipboard API calls.

## Non-Functional Requirements
- **Responsive Design**: The buttons must scale appropriately and not obscure critical parts of the image, adhering to the existing Tailwind CSS sleek/modern style.
- **Browser Compatibility**: The Clipboard API implementation should include reasonable error handling if the browser lacks support or permissions.

## Acceptance Criteria
- [ ] Both "Save" and "Copy" buttons appear on the hero image and all history images.
- [ ] Clicking "Save" downloads the image with the correct `{prompt}-{timestamp}.png` filename structure.
- [ ] Clicking "Copy" successfully places the image into the system clipboard.
- [ ] Clicking either button provides temporary visual feedback (e.g., icon change to a checkmark).
- [ ] Automated or manual verification confirms the functionality.

## Out of Scope
- Adding a "Share" button for social media integration.
- Backend storage of saved/copied states.