# Docker Setup Guide

This repository contains a complete Docker setup for running the Flask application with MongoDB.

## Prerequisites

- Docker installed on your system
- Docker Compose installed

## Quick Start

1. **Build and run all services:**

```bash
docker-compose up -d --build
```

This will start:
- **MongoDB** on `http://localhost:27017`
- **Backend Flask API** on `http://localhost:9000`
- **Frontend Flask App** on `http://localhost:5000`

2. **Access the application:**

- Frontend: http://localhost:5000
- Backend API: http://localhost:9000

3. **View logs:**

```bash
docker-compose logs -f
```

## Available Commands

**Start services:**
```bash
docker-compose up -d
```

**Stop services:**
```bash
docker-compose down
```

**Stop services and remove volumes:**
```bash
docker-compose down -v
```

**View logs for specific service:**
```bash
docker-compose logs -f backend
docker-compose logs -f frontend
docker-compose logs -f mongodb
```

**Rebuild images:**
```bash
docker-compose build --no-cache
```

## Environment Variables

MongoDB credentials are set in `docker-compose.yml`:
- Username: `admin`
- Password: `password`

To customize, edit the `docker-compose.yml` file.

## Troubleshooting

**Port conflicts:** If ports 5000, 9000, or 27017 are in use, modify the port mappings in `docker-compose.yml`.

**Container won't start:** Check logs with `docker-compose logs <service_name>`.

**Can't connect to backend from frontend:** Ensure services are on the same network (already configured in docker-compose.yml).
