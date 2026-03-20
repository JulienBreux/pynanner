# Specification - Add Footer Mention

## Overview
This track adds a subtle footer to the bottom right of the application interface with the text "With <3 Julien Breux", linking back to the official GitHub repository. To maintain flexibility for users deploying their own instances, this mention can be hidden via an environment variable.

## User Stories
- **Attribution**: As the author, I want a small attribution link in the footer so users can easily find the source code.
- **Customization**: As a user deploying my own instance, I want the ability to hide this footer mention using an environment variable if I prefer a completely clean UI.

## Functional Requirements
- **Footer Display**: A fixed footer must be added to the bottom right of the `index.html` page.
- **Content**: The footer must display the text "With <3 Julien Breux".
- **Link**: The text must be a clickable hyperlink pointing to `https://github.com/JulienBreux/pynanner`.
- **Environment Variable Flag**: The application backend must read the `HIDE_FOOTER_MENTION` environment variable.
- **Hide Logic**: If `HIDE_FOOTER_MENTION` is set to a "truthy" value (e.g., `true`, `1`, `yes`, case-insensitive), the backend must not render the footer in the HTML (or pass a flag to the template to hide it).

## Non-Functional Requirements
- **Styling**: The footer must use Tailwind CSS to appear fixed at the bottom right (`fixed bottom-2 right-2`), with tiny typography (`text-xs`), and a subtle muted gray color (`text-gray-400 hover:text-gray-600`) to avoid distracting from the main UI.
- **Backend Passing**: The visibility state should be determined server-side in Flask and passed to the Jinja template to prevent rendering the HTML entirely when disabled, rather than hiding it via client-side CSS.

## Acceptance Criteria
- [ ] By default (without the env var), the "With <3 Julien Breux" link appears in the bottom right corner of the screen.
- [ ] Clicking the link opens `https://github.com/JulienBreux/pynanner` in a new tab (`target="_blank"`).
- [ ] Setting `HIDE_FOOTER_MENTION=true` (or `1`, `yes`) in the `.env` file completely removes the footer from the rendered page.
- [ ] Automated tests verify the presence or absence of the footer based on the configuration.

## Out of Scope
- Adding complex configuration UI to toggle the footer; it is strictly managed via the environment variable.