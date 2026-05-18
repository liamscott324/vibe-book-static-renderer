# Docker Configuration

This folder contains Docker configuration files for deploying the BrightLearn Static Renderer.

## Files

- **nginx.conf** - Nginx configuration for serving static sites
- **supervisord.conf** - Supervisor configuration for managing processes

## Architecture

The Docker container runs two processes managed by Supervisor:

1. **Watcher** - Python process monitoring `batch-process/` folder
2. **Nginx** - Web server serving `rendered/` folder on port 8080

## Usage

See [DEPLOYMENT.md](../DEPLOYMENT.md) for complete deployment guide.

### Quick Start

```bash
# From project root
docker-compose up -d

# View logs
docker-compose logs -f

# Access web interface
http://localhost:8080/
```

## Nginx Configuration

- **Port:** 8080
- **Root:** `/app/rendered`
- **Features:**
  - Directory listing enabled
  - CORS enabled
  - Static asset caching
  - Security headers

## Supervisor Configuration

Manages two programs:

- **watcher** - Auto-restarts on failure
- **nginx** - Auto-restarts on failure

Logs are written to `/var/log/supervisor/`
