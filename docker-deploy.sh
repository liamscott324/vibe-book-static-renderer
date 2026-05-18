#!/bin/bash

# BrightLearn Static Renderer - Docker Deployment Helper Script

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Functions
print_success() {
    echo -e "${GREEN}✅ $1${NC}"
}

print_error() {
    echo -e "${RED}❌ $1${NC}"
}

print_info() {
    echo -e "${YELLOW}ℹ️  $1${NC}"
}

# Check if Docker is installed
check_docker() {
    if ! command -v docker &> /dev/null; then
        print_error "Docker is not installed. Please install Docker first."
        exit 1
    fi
    
    if ! command -v docker-compose &> /dev/null; then
        print_error "Docker Compose is not installed. Please install Docker Compose first."
        exit 1
    fi
    
    print_success "Docker and Docker Compose are installed"
}

# Check if .env exists
check_env() {
    if [ ! -f .env ]; then
        print_error ".env file not found"
        print_info "Creating .env from .env.example..."
        cp .env.example .env
        print_info "Please edit .env with your LLM API credentials"
        print_info "Run: nano .env"
        exit 1
    fi
    print_success ".env file found"
}

# Build and start
start() {
    print_info "Building and starting BrightLearn Renderer..."
    docker-compose up -d --build
    print_success "Container started"
    print_info "View logs: docker-compose logs -f"
    print_info "Access web interface: http://localhost:8080/"
}

# Stop
stop() {
    print_info "Stopping BrightLearn Renderer..."
    docker-compose down
    print_success "Container stopped"
}

# Restart
restart() {
    print_info "Restarting BrightLearn Renderer..."
    docker-compose restart
    print_success "Container restarted"
}

# View logs
logs() {
    docker-compose logs -f
}

# Status
status() {
    docker-compose ps
}

# Process a file
process() {
    if [ -z "$1" ]; then
        print_error "Please provide a JSON file path"
        echo "Usage: $0 process <file.json>"
        exit 1
    fi
    
    if [ ! -f "$1" ]; then
        print_error "File not found: $1"
        exit 1
    fi
    
    print_info "Copying $1 to batch-process/..."
    cp "$1" batch-process/
    print_success "File copied. Processing will start automatically."
    print_info "View logs: docker-compose logs -f"
}

# Shell access
shell() {
    print_info "Opening shell in container..."
    docker-compose exec brightlearn-renderer bash
}

# Clean
clean() {
    print_info "Cleaning up..."
    docker-compose down -v
    print_success "Cleanup complete"
}

# Help
help() {
    echo "BrightLearn Static Renderer - Docker Deployment Helper"
    echo ""
    echo "Usage: $0 [command]"
    echo ""
    echo "Commands:"
    echo "  start       Build and start the container"
    echo "  stop        Stop the container"
    echo "  restart     Restart the container"
    echo "  logs        View container logs (follow mode)"
    echo "  status      Show container status"
    echo "  process     Copy JSON file to batch-process folder"
    echo "  shell       Open bash shell in container"
    echo "  clean       Stop and remove container with volumes"
    echo "  help        Show this help message"
    echo ""
    echo "Examples:"
    echo "  $0 start"
    echo "  $0 process brightlearn_books.json"
    echo "  $0 logs"
    echo "  $0 status"
}

# Main
main() {
    check_docker
    
    case "$1" in
        start)
            check_env
            start
            ;;
        stop)
            stop
            ;;
        restart)
            restart
            ;;
        logs)
            logs
            ;;
        status)
            status
            ;;
        process)
            process "$2"
            ;;
        shell)
            shell
            ;;
        clean)
            clean
            ;;
        help|--help|-h|"")
            help
            ;;
        *)
            print_error "Unknown command: $1"
            help
            exit 1
            ;;
    esac
}

main "$@"
