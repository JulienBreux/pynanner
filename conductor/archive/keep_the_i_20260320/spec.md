# Specification - Keep the image generated history in current page. No need database.

## Overview
This track introduces a feature to maintain a transient history of generated images within the current browser session. Instead of replacing the current image every time a new prompt is submitted, the application will retain older images on the page. Because a database is not required, this state will be entirely DOM-driven using HTMX interactions.

## User Stories
- **Maintain Context**: As a user, I want to see my previously generated images on the same page so that I can compare variations of my prompts without losing my earlier work.
- **Clear Active Image**: As a user, I want the most recently generated image to be prominently displayed as the "hero" image.
- **Review History**: As a user, I want to see older images in a smaller, scrollable carousel below the main image, along with the prompt I used to generate them.

## Functional Requirements
- **HTMX DOM Manipulation**: Modify the HTMX response from the `/generate` endpoint. Instead of replacing the entire target (`hx-swap="innerHTML"`), it must utilize HTMX Out-of-Band Swaps (`hx-swap-oob`) or standard prepend swapping (`hx-swap="afterbegin"`) to update multiple areas of the DOM.
- **Hero Image Update**: The newest image must replace the current "hero" image.
- **Carousel Append**: The *previous* hero image (or the new image directly) must be pushed into a history container (carousel) located below the hero section.
- **Prompt Display**: Each image in the history carousel must display the original text prompt used to generate it.
- **Transient State**: The history is maintained purely in the browser's DOM. Reloading the page will clear the history.

## Non-Functional Requirements
- **Responsive Design**: The hero image and the smaller carousel must be responsive and follow the established "Sleek/Modern" Tailwind CSS guidelines.
- **Performance**: The history list should not significantly slow down the page rendering (though memory limits of base64 images in DOM apply).

## Acceptance Criteria
- [ ] Submitting a prompt displays the new image prominently.
- [ ] Submitting a *second* prompt displays the new image prominently AND moves the first image (along with its text prompt) into a secondary history list below.
- [ ] The history list displays images in reverse chronological order (newest prepended to the top/left of the list).
- [ ] Refreshing the page clears the history.
- [ ] Automated tests verify the new HTMX swapping behavior and HTML structure.

## Out of Scope
- Persisting the history to LocalStorage, SessionStorage, or a backend database.
- Features to delete specific images from the history or download them as a zip.