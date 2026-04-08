# CI/CD Pipeline Setup Guide

## What This Pipeline Does

This GitHub Actions CI/CD pipeline automates:

1. **Testing** - Runs tests and checks when code is pushed
2. **Building** - Creates Docker images and pushes to GitHub Container Registry
3. **Deploying** - Automatically deploys to your server via SSH

## Required GitHub Secrets

Go to your repository **Settings → Secrets and variables → Actions** and add these secrets:

### For Deployment (Deploy step only)
- `HOST` - Your server IP/hostname
- `USERNAME` - SSH username
- `PASSWORD` - SSH password (or use SSH key instead)
- `PORT` - SSH port (usually 22)

**Example:**
```
HOST = 123.45.67.89
USERNAME = your_ssh_user
PASSWORD = your_ssh_password
PORT = 22
```

## How It Works

### 1. **Test Job** (runs first)
- Checks out your code
- Sets up Python 3.10
- Installs dependencies from `pyproject.toml`
- Starts MongoDB service
- Verifies MongoDB connection
- Runs basic linting (optional)

### 2. **Build Job** (runs after tests pass)
- Builds Docker images from your Dockerfile
- Pushes to GitHub Container Registry (GHCR)
- Caches layers for faster builds

### 3. **Deploy Job** (runs only on `main` branch pushes)
- Connects to your server via SSH
- Pulls latest code from GitHub
- Runs `docker-compose up` to deploy
- Restarts all services

## File Location

This file is: `.github/workflows/ci-cd.yaml`

## Triggering the Pipeline

The pipeline runs automatically on:
- **Push** to `main` branch → Full CI/CD pipeline (test → build → deploy)
- **Pull requests** to `main` → Only test and build (no deploy)

## Manual Trigger (Optional)

To enable manual deployment, add this to the workflow:

```yaml
on:
  push:
    branches:
      - main
  pull_request:
    branches:
      - main
  workflow_dispatch:  # Allows manual trigger
```

## Monitoring

View pipeline status:
1. Go to your GitHub repository
2. Click **Actions** tab
3. See all workflow runs with status (✅ passed, ❌ failed)

## Troubleshooting

**Deploy step fails?**
- Check SSH credentials in Secrets
- Verify server path in the deploy script
- Ensure `docker-compose` is installed on server

**Build step fails?**
- Check logs in the **Build Docker Images** step
- Ensure `Dockerfile` is valid
- Check `pyproject.toml` for correct dependencies

**MongoDB connection fails?**
- Service container might not be ready
- Check MONGO_URI credentials
- Verify MongoDB is running in docker-compose

## Next Steps

1. Add your SSH credentials to GitHub Secrets
2. Update the `/path/to/FlaskApp` in the deploy script to your actual server path
3. Push code to `main` branch to trigger the pipeline
4. Go to Actions tab to monitor the deployment
