---
title: AI Code Deployer - Containerized
emoji: 🤖
colorFrom: blue
colorTo: green
sdk: docker
sdk_version: "1.0"
app_file: main.py
pinned: false
---

# AI Code Deployer - Containerized

This repository contains a small FastAPI application that generates and deploys code to GitHub Pages. The project has been containerized with a Dockerfile for deployment on Hugging Face Spaces (or any Docker-enabled host).

Key notes:
- The app listens on port 7860 by default (Hugging Face Spaces convention). You can override the port using the `PORT` environment variable.
- Required environment variables:
  - OPENAI_API_KEY
  - GITHUB_PAT
  - GITHUB_OWNER
  - SECRET

Build and run locally:

```bash
# From project root
docker build -t ai-code-deployer:latest .
docker run --rm -p 7860:7860 \
  -e OPENAI_API_KEY="$OPENAI_API_KEY" \
  -e GITHUB_PAT="$GITHUB_PAT" \
  -e GITHUB_OWNER="$GITHUB_OWNER" \
  ai-code-deployer:latest
```

Deploy to Hugging Face Spaces (Docker):

1. Create a new Space and choose the `Docker` option.
2. Upload the repository (or connect to GitHub). Ensure `Dockerfile` is at the repo root.
3. Set the required environment variables in the Space settings.
4. The Space will build the image and expose it on port 7860.

Troubleshooting:
- If the image build fails due to missing system libs for packages, add them to the `apt-get install` list in the `Dockerfile`.
- Keep dependencies pinned in `requirements.txt` for reproducible builds.

Note on `start.sh`:
- The original `start.sh` script was removed because the `Dockerfile` now invokes `uvicorn` directly. A marker file `start.sh.removed` was added to the repository as confirmation.
