#!/bin/bash

# Personal Budget App - Simple Deployment Script
# Usage: ./deploy.sh [command]
# Commands: start, stop, restart, build, logs, clean

set -e

PROJECT_NAME="personal-budget"
COMPOSE_FILE="docker-compose.yml"

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

function print_info() {
    echo -e "${GREEN}[INFO]${NC} $1"
}

function print_warn() {
    echo -e "${YELLOW}[WARN]${NC} $1"
}

function print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

function check_docker() {
    if ! command -v docker &> /dev/null; then
        print_error "Docker is not installed. Please install Docker first."
        exit 1
    fi

    if ! command -v docker-compose &> /dev/null && ! docker compose version &> /dev/null; then
        print_error "Docker Compose is not installed. Please install Docker Compose first."
        exit 1
    fi
}

function create_data_dir() {
    if [ ! -d "./data" ]; then
        print_info "Creating data directory for SQLite database..."
        mkdir -p ./data
    fi
}

function start() {
    print_info "Starting $PROJECT_NAME..."
    create_data_dir
    docker-compose -f $COMPOSE_FILE up -d
    print_info "Application started successfully!"
    print_info "Frontend: http://localhost:3000"
    print_info "Backend API: http://localhost:8000"
    print_info "API Docs: http://localhost:8000/docs"
}

function stop() {
    print_info "Stopping $PROJECT_NAME..."
    docker-compose -f $COMPOSE_FILE down
    print_info "Application stopped successfully!"
}

function restart() {
    print_info "Restarting $PROJECT_NAME..."
    stop
    start
}

function build() {
    print_info "Building $PROJECT_NAME..."
    create_data_dir
    docker-compose -f $COMPOSE_FILE build --no-cache
    print_info "Build completed successfully!"
}

function logs() {
    print_info "Showing logs for $PROJECT_NAME..."
    docker-compose -f $COMPOSE_FILE logs -f
}

function status() {
    print_info "Status of $PROJECT_NAME services:"
    docker-compose -f $COMPOSE_FILE ps
}

function clean() {
    print_warn "This will remove all containers, volumes, and images for $PROJECT_NAME"
    read -p "Are you sure? (y/N) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        print_info "Cleaning up..."
        docker-compose -f $COMPOSE_FILE down -v --rmi all
        print_info "Cleanup completed!"
    else
        print_info "Cleanup cancelled."
    fi
}

function show_help() {
    cat << EOF
Personal Budget App - Deployment Script

Usage: ./deploy.sh [command]

Commands:
  start     Start the application (default)
  stop      Stop the application
  restart   Restart the application
  build     Build/rebuild the Docker images
  logs      Show application logs (follow mode)
  status    Show status of services
  clean     Remove all containers, volumes, and images
  help      Show this help message

Examples:
  ./deploy.sh              # Start the application
  ./deploy.sh build        # Build images
  ./deploy.sh logs         # View logs
  ./deploy.sh clean        # Clean up everything

After starting:
  - Frontend: http://localhost:3000
  - Backend API: http://localhost:8000
  - API Docs: http://localhost:8000/docs

Data persistence:
  - SQLite database is stored in ./data/budget.db
  - Backup this directory to preserve your data

EOF
}

# Main script logic
check_docker

COMMAND=${1:-start}

case $COMMAND in
    start)
        start
        ;;
    stop)
        stop
        ;;
    restart)
        restart
        ;;
    build)
        build
        ;;
    logs)
        logs
        ;;
    status)
        status
        ;;
    clean)
        clean
        ;;
    help|--help|-h)
        show_help
        ;;
    *)
        print_error "Unknown command: $COMMAND"
        echo
        show_help
        exit 1
        ;;
esac
