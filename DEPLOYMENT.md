# BrightLearn Static Renderer - Deployment Guide

Complete guide to deploy the BrightLearn Static Renderer using Docker with automatic file watching and web serving.

---

## Table of Contents

1. [Architecture Overview](#architecture-overview)
2. [Prerequisites](#prerequisites)
3. [Quick Start](#quick-start)
4. [Deployment Options](#deployment-options)
5. [Usage After Deployment](#usage-after-deployment)
6. [Accessing Generated Sites](#accessing-generated-sites)
7. [Monitoring and Logs](#monitoring-and-logs)
8. [Troubleshooting](#troubleshooting)

---

## Architecture Overview

The Docker deployment includes:

- **Python Watcher** - Monitors `batch-process/` folder for new JSON files
- **Nginx Web Server** - Serves generated static sites on port 8080
- **Supervisor** - Manages both processes
- **Volume Mounts** - Persistent storage for input/output/logs

```
┌─────────────────────────────────────────┐
│         Docker Container                │
│                                         │
│  ┌──────────────┐   ┌──────────────┐  │
│  │   Watcher    │   │    Nginx     │  │
│  │  (Python)    │   │  Port 8080   │  │
│  └──────────────┘   └──────────────┘  │
│         │                   │          │
│         ▼                   ▼          │
│  batch-process/      rendered/        │
│  (input)             (output)         │
└─────────────────────────────────────────┘
         │                   │
         ▼                   ▼
    Host Folders (Mounted Volumes)
```

---

## Prerequisites

- **Docker** 20.10+ - [Install Docker](https://docs.docker.com/get-docker/)
- **Docker Compose** 1.29+ - [Install Docker Compose](https://docs.docker.com/compose/install/)
- **Git** - [Install Git](https://git-scm.com/downloads)

**Verify installation:**

```bash
docker --version
docker-compose --version
```

---

## Quick Start

### Step 1: Clone Repository

```bash
git clone https://github.com/liamscott324/vibe-book-static-renderer.git
cd vibe-book-static-renderer
```

### Step 2: Configure Environment

Create `.env` file from example:

```bash
cp .env.example .env
```

Edit `.env` with your LLM API credentials:

```bash
nano .env
```

**Recommended configuration:**

```env
LLM_PROVIDER=openai-compatible
LLM_BASE_URL=https://api.deepinfra.com/v1/openai
LLM_API_KEY=your_deepinfra_api_key_here
LLM_MODEL=Qwen/Qwen3-14B
LLM_TEMPERATURE=0.1
LLM_MAX_TOKENS=4096
LLM_TIMEOUT_SECONDS=300
LLM_MAX_RETRIES=5
```

### Step 3: Build and Start

```bash
docker-compose up -d --build
```

**Expected output:**

```
Creating network "vibe-book-static-renderer_default" with the default driver
Building brightlearn-renderer
...
Successfully built abc123def456
Successfully tagged vibe-book-static-renderer_brightlearn-renderer:latest
Creating brightlearn-renderer ... done
```

### Step 4: Verify Running

```bash
docker-compose ps
```

**Expected output:**

```
        Name                      Command               State           Ports
----------------------------------------------------------------------------------
brightlearn-renderer   /usr/bin/supervisord -c /e ...   Up      0.0.0.0:8080->8080/tcp
```

### Step 5: Check Logs

```bash
docker-compose logs -f
```

You should see:

```
brightlearn-renderer | INFO     | BrightLearn Static Book Renderer - Batch Watcher Mode
brightlearn-renderer | INFO     | Starting file watcher on: /app/batch-process
brightlearn-renderer | INFO     | Watching for .json files...
brightlearn-renderer | INFO     | Press Ctrl+C to stop
```

---

## Deployment Options

### Option 1: Docker Compose (Recommended)

**Start:**
```bash
docker-compose up -d
```

**Stop:**
```bash
docker-compose down
```

**Restart:**
```bash
docker-compose restart
```

**Rebuild after code changes:**
```bash
docker-compose up -d --build
```

### Option 2: Docker Run

```bash
docker build -t brightlearn-renderer .

docker run -d \
  --name brightlearn-renderer \
  -p 8080:8080 \
  -v $(pwd)/batch-process:/app/batch-process \
  -v $(pwd)/rendered:/app/rendered \
  -v $(pwd)/logs:/app/logs \
  -v $(pwd)/.env:/app/.env:ro \
  --restart unless-stopped \
  brightlearn-renderer
```

### Option 3: Production Deployment

For production, use Docker Swarm or Kubernetes:

**Docker Swarm:**
```bash
docker stack deploy -c docker-compose.yml brightlearn
```

**Kubernetes:**
Create deployment YAML based on the Docker Compose configuration.

---

## Usage After Deployment

### Processing JSON Files

Once deployed, the watcher automatically processes any JSON file you copy to `batch-process/`:

**Step 1: Copy JSON file**

```bash
cp your_books.json batch-process/
```

**Step 2: Watch automatic processing**

```bash
docker-compose logs -f
```

You'll see:

```
brightlearn-renderer | INFO     | New file detected: your_books.json
brightlearn-renderer | INFO     | Waiting for file to be fully written...
brightlearn-renderer | INFO     | File ready, processing: your_books.json
brightlearn-renderer | INFO     | Processing file: your_books.json
brightlearn-renderer | INFO     | Successfully loaded 5 books from your_books.json
brightlearn-renderer | INFO     | Starting render for dataset: your_books
brightlearn-renderer | INFO     | Rendering book: Book Title...
brightlearn-renderer | INFO     | Successfully translated book_id=...
brightlearn-renderer | INFO     | Render complete. Output: /app/rendered/your_books
brightlearn-renderer | INFO     | Successfully rendered 5 books to rendered/your_books/
```

**Step 3: Output is automatically available**

The generated site is immediately accessible at:
```
http://localhost:8080/your_books/index.html
```

---

## Accessing Generated Sites

### Local Access

After processing, open in your browser:

```
http://localhost:8080/
```

You'll see a directory listing of all generated datasets:

```
Index of /
- brightlearn_books/
- your_books/
- another_dataset/
```

Click any folder to browse the generated static site.

**Direct access to a specific dataset:**

```
http://localhost:8080/brightlearn_books/index.html
```

### Remote Access

If deployed on a server, replace `localhost` with your server IP or domain:

```
http://your-server-ip:8080/
http://your-domain.com:8080/
```

### Production Setup with Reverse Proxy

For production, use nginx or Traefik as reverse proxy:

**Nginx reverse proxy example:**

```nginx
server {
    listen 80;
    server_name books.yourdomain.com;

    location / {
        proxy_pass http://localhost:8080;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

Then access at: `http://books.yourdomain.com/`

---

## Monitoring and Logs

### View All Logs

```bash
docker-compose logs -f
```

### View Watcher Logs Only

```bash
docker-compose logs -f | grep watcher
```

### View Nginx Logs Only

```bash
docker-compose logs -f | grep nginx
```

### Access Container Shell

```bash
docker-compose exec brightlearn-renderer bash
```

Inside container:

```bash
# Check watcher status
ps aux | grep watcher

# Check nginx status
ps aux | grep nginx

# View application logs
tail -f /app/logs/app_*.log

# View supervisor logs
tail -f /var/log/supervisor/watcher.out.log
tail -f /var/log/supervisor/nginx.out.log
```

### Check Container Health

```bash
docker-compose ps
```

Look for `Up (healthy)` status.

### Monitor Resource Usage

```bash
docker stats brightlearn-renderer
```

---

## Folder Structure After Deployment

```
vibe-book-static-renderer/
├── batch-process/              # Input folder (mounted)
│   ├── .gitkeep
│   └── your_books.json        # Copy JSON files here
├── rendered/                   # Output folder (mounted, served by nginx)
│   ├── .gitkeep
│   ├── brightlearn_books/     # Generated site 1
│   │   ├── index.html
│   │   ├── assets/
│   │   └── books/
│   └── your_books/            # Generated site 2
│       ├── index.html
│       ├── assets/
│       └── books/
├── logs/                       # Logs folder (mounted)
│   ├── app_20260518.log
│   ├── translation_cache.json
│   └── .gitkeep
├── docker/
│   ├── nginx.conf
│   └── supervisord.conf
├── Dockerfile
├── docker-compose.yml
└── .env                        # Configuration (mounted read-only)
```

---

## Workflow Example

### Complete Workflow

1. **Start the container:**
   ```bash
   docker-compose up -d
   ```

2. **Copy a JSON file:**
   ```bash
   cp brightlearn_books.json batch-process/
   ```

3. **Watch processing:**
   ```bash
   docker-compose logs -f
   ```

4. **Open browser:**
   ```
   http://localhost:8080/brightlearn_books/index.html
   ```

5. **Test language switcher:**
   - Click on any book
   - Click flag icons: 🇬🇧 🇪🇸 🇫🇷 🇩🇪

6. **Process another file:**
   ```bash
   cp another_dataset.json batch-process/
   ```

7. **Access new site:**
   ```
   http://localhost:8080/another_dataset/index.html
   ```

---

## Troubleshooting

### Container Won't Start

**Check logs:**
```bash
docker-compose logs
```

**Common issues:**
- Missing `.env` file → Create from `.env.example`
- Port 8080 already in use → Change port in `docker-compose.yml`
- Invalid LLM credentials → Check `.env` configuration

### Watcher Not Processing Files

**Check watcher is running:**
```bash
docker-compose exec brightlearn-renderer ps aux | grep watcher
```

**Check logs:**
```bash
docker-compose logs -f | grep watcher
```

**Common issues:**
- File permissions → Ensure `batch-process/` is writable
- Invalid JSON → Check file format
- LLM API errors → Check `.env` credentials

### Cannot Access Web Interface

**Check nginx is running:**
```bash
docker-compose exec brightlearn-renderer ps aux | grep nginx
```

**Test from inside container:**
```bash
docker-compose exec brightlearn-renderer curl http://localhost:8080/
```

**Common issues:**
- Port not exposed → Check `docker-compose.yml` ports section
- Firewall blocking → Allow port 8080
- No files rendered yet → Process a JSON file first

### Translations Not Working

**Check LLM configuration:**
```bash
docker-compose exec brightlearn-renderer cat /app/.env
```

**Check logs for errors:**
```bash
docker-compose logs -f | grep ERROR
```

**Test LLM connectivity:**
```bash
docker-compose exec brightlearn-renderer curl -I https://api.deepinfra.com
```

### Clear Cache and Restart

```bash
# Stop container
docker-compose down

# Clear translation cache
rm logs/translation_cache.json

# Clear rendered output
rm -rf rendered/*

# Restart
docker-compose up -d
```

---

## Updating the Application

### Update Code

```bash
# Pull latest changes
git pull origin main

# Rebuild and restart
docker-compose up -d --build
```

### Update Dependencies

Edit `requirements.txt`, then:

```bash
docker-compose up -d --build
```

### Update Configuration

Edit `.env`, then:

```bash
docker-compose restart
```

---

## Stopping and Cleanup

### Stop Container

```bash
docker-compose down
```

### Stop and Remove Volumes

```bash
docker-compose down -v
```

### Remove Images

```bash
docker-compose down --rmi all
```

### Complete Cleanup

```bash
docker-compose down -v --rmi all
rm -rf rendered/* logs/*.log
```

---

## Production Checklist

- [ ] Use strong LLM API key
- [ ] Set up reverse proxy (nginx/Traefik)
- [ ] Enable HTTPS with SSL certificate
- [ ] Configure firewall rules
- [ ] Set up log rotation
- [ ] Monitor disk space for `rendered/` folder
- [ ] Set up automated backups
- [ ] Configure resource limits in docker-compose.yml
- [ ] Use Docker secrets for sensitive data
- [ ] Set up monitoring (Prometheus/Grafana)

---

## Quick Reference

### Essential Commands

```bash
# Start
docker-compose up -d

# Stop
docker-compose down

# Restart
docker-compose restart

# View logs
docker-compose logs -f

# Process file
cp file.json batch-process/

# Access web interface
http://localhost:8080/

# Shell access
docker-compose exec brightlearn-renderer bash

# Check status
docker-compose ps
```

---

## Support

For issues:
1. Check logs: `docker-compose logs -f`
2. Review troubleshooting section above
3. Check GitHub issues
4. Verify `.env` configuration

---

**Happy deploying! 🚀**
