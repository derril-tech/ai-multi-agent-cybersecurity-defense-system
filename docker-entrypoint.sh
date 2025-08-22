#!/bin/bash

# Docker entrypoint script for SentinelMesh AI
set -e

# Function to wait for database
wait_for_postgres() {
    echo "Waiting for PostgreSQL to be ready..."
    while ! pg_isready -h postgres -p 5432 -U sentinelmesh; do
        sleep 2
    done
    echo "PostgreSQL is ready!"
}

# Function to wait for Redis
wait_for_redis() {
    echo "Waiting for Redis to be ready..."
    while ! redis-cli -h redis -p 6379 -a $REDIS_PASSWORD ping; do
        sleep 2
    done
    echo "Redis is ready!"
}

# Function to run database migrations
run_migrations() {
    echo "Running database migrations..."
    cd /app/backend
    alembic upgrade head
    echo "Database migrations completed!"
}

# Function to start backend API
start_backend() {
    echo "Starting SentinelMesh AI Backend API..."
    cd /app/backend
    
    # Set environment variables
    export PYTHONPATH=/app/backend
    export DATABASE_URL="postgresql://sentinelmesh:${POSTGRES_PASSWORD:-secure_password}@postgres:5432/sentinelmesh"
    export REDIS_URL="redis://:${REDIS_PASSWORD:-redis_password}@redis:6379/0"
    
    # Start the API server
    exec uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
}

# Function to start frontend
start_frontend() {
    echo "Starting SentinelMesh AI Frontend..."
    cd /app/frontend
    
    # Set environment variables
    export NEXT_PUBLIC_API_URL=${NEXT_PUBLIC_API_URL:-http://api:8000}
    export NEXT_PUBLIC_WS_URL=${NEXT_PUBLIC_WS_URL:-ws://api:8000}
    export NODE_ENV=${NODE_ENV:-production}
    
    # Start the Next.js server
    exec npm start
}

# Function to start both services
start_all() {
    echo "Starting SentinelMesh AI System..."
    
    # Wait for dependencies
    wait_for_postgres
    wait_for_redis
    
    # Run migrations
    run_migrations
    
    # Start both services in background
    start_backend &
    BACKEND_PID=$!
    
    # Wait a bit for backend to start
    sleep 5
    
    start_frontend &
    FRONTEND_PID=$!
    
    # Wait for processes
    wait $BACKEND_PID $FRONTEND_PID
}

# Function to show help
show_help() {
    echo "SentinelMesh AI Docker Entrypoint"
    echo ""
    echo "Usage:"
    echo "  docker-entrypoint.sh [COMMAND]"
    echo ""
    echo "Commands:"
    echo "  backend     Start only the backend API"
    echo "  frontend    Start only the frontend"
    echo "  all         Start both backend and frontend (default)"
    echo "  migrate     Run database migrations only"
    echo "  health      Run health check"
    echo "  help        Show this help message"
    echo ""
}

# Function to run health check
health_check() {
    echo "Running health checks..."
    
    # Check backend health
    if curl -f http://localhost:8000/health > /dev/null 2>&1; then
        echo "✓ Backend API is healthy"
    else
        echo "✗ Backend API is not responding"
        exit 1
    fi
    
    # Check frontend health
    if curl -f http://localhost:3000 > /dev/null 2>&1; then
        echo "✓ Frontend is healthy"
    else
        echo "✗ Frontend is not responding"
        exit 1
    fi
    
    echo "All services are healthy!"
}

# Main script logic
case "${1:-all}" in
    "backend")
        wait_for_postgres
        wait_for_redis
        run_migrations
        start_backend
        ;;
    "frontend")
        start_frontend
        ;;
    "all")
        start_all
        ;;
    "migrate")
        wait_for_postgres
        run_migrations
        ;;
    "health")
        health_check
        ;;
    "help"|"-h"|"--help")
        show_help
        ;;
    *)
        echo "Unknown command: $1"
        show_help
        exit 1
        ;;
esac
