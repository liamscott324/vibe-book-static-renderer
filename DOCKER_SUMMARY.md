# Docker Deployment - Quick Summary

## 🎯 What You Get

After deployment, you have:

✅ **Automatic File Watcher** - Monitors `batch-process/` folder 24/7
✅ **Web Server** - Nginx serving generated sites on port 8080
✅ **Persistent Storage** - All data saved to host folders
✅ **Auto-Restart** - Container restarts automatically on failure
✅ **Easy Access** - Browse all generated sites via web interface

---

## 🚀 Quick Start (3 Steps)

### 1. Configure

```bash
cp .env.example .env
nano .env  # Add your LLM API key
```

### 2. Deploy

```bash
./docker-deploy.sh start
```

### 3. Use

```bash
# Copy JSON file
cp your_books.json batch-process/

# Open browser
http://localhost:8080/
```

**That's it!** 🎉

---

## 📁 Files Created

```
vibe-book-static-renderer/
├── Dockerfile                  # Container definition
├── docker-compose.yml          # Orchestration config
├── .dockerignore              # Build exclusions
├── docker-deploy.sh           # Helper script
├── DEPLOYMENT.md              # Full deployment guide
└── docker/
    ├── nginx.conf             # Web server config
    ├── supervisord.conf       # Process manager config
    └── README.md              # Docker folder docs
```

---

## 🔧 How It Works

```
┌─────────────────────────────────────────────┐
│           Docker Container                  │
│                                             │
│  ┌──────────────┐      ┌──────────────┐   │
│  │   Watcher    │      │    Nginx     │   │
│  │  (Python)    │      │  Port 8080   │   │
│  │              │      │              │   │
│  │ Monitors:    │      │ Serves:      │   │
│  │ batch-process│      │ rendered/    │   │
│  └──────────────┘      └──────────────┘   │
│         │                      │           │
│         ▼                      ▼           │
│  ┌──────────────┐      ┌──────────────┐   │
│  │ Input Files  │      │ Static Sites │   │
│  └──────────────┘      └──────────────┘   │
└─────────────────────────────────────────────┘
         │                      │
         ▼                      ▼
    Host Folders (Mounted Volumes)
```

**Process Flow:**

1. You copy `file.json` → `batch-process/`
2. Watcher detects new file
3. Watcher processes JSON (loads, translates, renders)
4. Output saved to `rendered/file/`
5. Nginx immediately serves at `http://localhost:8080/file/`

---

## 📝 Essential Commands

### Using Helper Script

```bash
# Start container
./docker-deploy.sh start

# Process a file
./docker-deploy.sh process brightlearn_books.json

# View logs
./docker-deploy.sh logs

# Check status
./docker-deploy.sh status

# Stop container
./docker-deploy.sh stop

# Shell access
./docker-deploy.sh shell

# Clean up
./docker-deploy.sh clean
```

### Using Docker Compose Directly

```bash
# Start
docker-compose up -d

# Stop
docker-compose down

# Logs
docker-compose logs -f

# Restart
docker-compose restart

# Status
docker-compose ps
```

---

## 🌐 Accessing Generated Sites

### After Processing

When a file is processed, you'll see in logs:

```
INFO | Successfully rendered 5 books to rendered/brightlearn_books/
```

**Access the site:**

```
http://localhost:8080/brightlearn_books/index.html
```

### Browse All Sites

Visit the root URL to see all generated datasets:

```
http://localhost:8080/
```

You'll see a directory listing:

```
Index of /
- brightlearn_books/
- your_books/
- another_dataset/
```

Click any folder to browse that site.

---

## 🔍 Monitoring

### View Logs

```bash
# All logs
docker-compose logs -f

# Watcher only
docker-compose logs -f | grep watcher

# Nginx only
docker-compose logs -f | grep nginx
```

### Check Container Health

```bash
docker-compose ps
```

Look for `Up (healthy)` status.

### Inside Container

```bash
# Access shell
docker-compose exec brightlearn-renderer bash

# Check processes
ps aux | grep -E 'watcher|nginx'

# View app logs
tail -f /app/logs/app_*.log

# View supervisor logs
tail -f /var/log/supervisor/watcher.out.log
```

---

## 🎨 Complete Workflow Example

```bash
# 1. Start container
./docker-deploy.sh start

# 2. Process first file
cp brightlearn_books.json batch-process/

# 3. Watch processing
docker-compose logs -f
# Wait for: "Successfully rendered 5 books..."

# 4. Open in browser
xdg-open http://localhost:8080/brightlearn_books/index.html

# 5. Test language switcher
# Click on a book → Click flag icons 🇬🇧 🇪🇸 🇫🇷 🇩🇪

# 6. Process another file
cp another_dataset.json batch-process/

# 7. Access new site
xdg-open http://localhost:8080/another_dataset/index.html

# 8. View all sites
xdg-open http://localhost:8080/
```

---

## 🛠️ Troubleshooting

### Container Won't Start

```bash
# Check logs
docker-compose logs

# Common fixes:
# - Ensure .env exists
# - Check port 8080 is free
# - Verify Docker is running
```

### Watcher Not Processing

```bash
# Check watcher is running
docker-compose exec brightlearn-renderer ps aux | grep watcher

# Check logs
docker-compose logs -f | grep watcher

# Restart container
docker-compose restart
```

### Cannot Access Web Interface

```bash
# Test from inside container
docker-compose exec brightlearn-renderer curl http://localhost:8080/

# Check nginx is running
docker-compose exec brightlearn-renderer ps aux | grep nginx

# Check port mapping
docker-compose ps
```

### Clear Cache and Restart

```bash
# Stop
docker-compose down

# Clear cache
rm logs/translation_cache.json

# Clear output
rm -rf rendered/*

# Restart
docker-compose up -d
```

---

## 📦 Volume Mounts

The container mounts these host folders:

| Host Path | Container Path | Purpose |
|-----------|----------------|---------|
| `./batch-process` | `/app/batch-process` | Input JSON files |
| `./rendered` | `/app/rendered` | Generated static sites |
| `./logs` | `/app/logs` | Application logs & cache |
| `./.env` | `/app/.env` | Configuration (read-only) |

**All data persists** even if container is removed!

---

## 🔒 Production Notes

For production deployment:

- ✅ Use reverse proxy (nginx/Traefik) with HTTPS
- ✅ Set up proper firewall rules
- ✅ Use Docker secrets for API keys
- ✅ Configure log rotation
- ✅ Monitor disk space
- ✅ Set up automated backups
- ✅ Use resource limits

See [DEPLOYMENT.md](DEPLOYMENT.md) for full production guide.

---

## 📚 Documentation

- **[DEPLOYMENT.md](DEPLOYMENT.md)** - Complete deployment guide
- **[SETUP.md](SETUP.md)** - Local development setup
- **[README.md](README.md)** - Full project documentation
- **[docker/README.md](docker/README.md)** - Docker config details

---

## 🎯 Key Benefits

✅ **Zero Manual Work** - Copy file → Auto-process → Auto-serve
✅ **Always Running** - 24/7 monitoring with auto-restart
✅ **Instant Access** - Sites available immediately after processing
✅ **Persistent Storage** - Data survives container restarts
✅ **Easy Scaling** - Add more containers for parallel processing
✅ **Simple Management** - One command to start/stop/restart

---

**Happy deploying! 🚀**

For detailed documentation, see [DEPLOYMENT.md](DEPLOYMENT.md)
