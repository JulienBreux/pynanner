# Specification - GitHub Actions Docker Workflow

## Overview
This track introduces a continuous integration and continuous deployment (CI/CD) pipeline using GitHub Actions. The goal is to automate the building of the PyNanner Docker image and seamlessly push it to the GitHub Container Registry (ghcr.io) whenever significant changes occur in the repository.

## User Stories
- **Automated Builds**: As a developer, I want GitHub to automatically build a Docker image when I push to the main branch or create a new release tag, so I don't have to build and distribute images manually.
- **Easy Deployment**: As a user or operator, I want to be able to pull pre-built, versioned Docker images directly from `ghcr.io` for fast and reliable deployments.

## Functional Requirements
- **Workflow File**: Create a new GitHub Actions workflow file in `.github/workflows/docker-publish.yml`.
- **Triggers**: The workflow must trigger on two specific events:
  - Any push to the `main` branch.
  - The creation of any tag (e.g., `v*`).
- **Permissions**: The workflow must be configured with `packages: write` and `contents: read` permissions to allow it to push images to the GitHub Container Registry.
- **Login Step**: The workflow must include a step to log into `ghcr.io` using the standard `GITHUB_TOKEN`.
- **Build and Push Step**: The workflow must utilize Docker Buildx to build the image from the existing `Dockerfile` and push it to `ghcr.io/<github-username>/pynanner`.
- **Tagging Strategy**:
  - Images built from the `main` branch should be tagged as `latest`.
  - Images built from a tag should use the Git tag name as the Docker tag.

## Non-Functional Requirements
- **Efficiency**: Utilize Docker layer caching within GitHub Actions (if feasible with standard actions like `docker/build-push-action`) to speed up subsequent builds.
- **Security**: Rely exclusively on the automatically provisioned `GITHUB_TOKEN`; do not require the user to manually configure Personal Access Tokens (PATs) for standard repository workflows.

## Acceptance Criteria
- [ ] A `.github/workflows/docker-publish.yml` file is created.
- [ ] The workflow defines triggers for pushes to `main` and pushes of new tags.
- [ ] The workflow successfully logs into `ghcr.io`.
- [ ] The workflow correctly tags the image (`latest` for main, specific version for tags).
- [ ] The workflow builds and pushes the image to the repository's package registry.

## Out of Scope
- Pushing images to Docker Hub or other third-party registries.
- Running the full Python test suite within this specific Docker publishing workflow (test workflows can be separate).