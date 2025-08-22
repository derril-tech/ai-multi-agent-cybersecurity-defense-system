#!/bin/bash

# Development script for SentinelMesh AI
# This script starts both the frontend and backend in development mode

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Check if required tools are installed
check_requirements() {
    print_status "Checking requirements..."
    
    # Check Node.js
    if ! command -v node &> /dev/null; then
        print_error "Node.js is not installed. Please install Node.js 18+"
        exit 1
    fi
    
    # Check npm
    if ! command -v npm &> /dev/null; then
        print_error "npm is not installed. Please install npm"
        exit 1
    fi
    
    # Check Python
    if ! command -v python3 &> /dev/null; then
        print_error "Python 3 is not installed. Please install Python 3.11+"
        exit 1
    fi
    
    # Check pip
    if ! command -v pip3 &> /dev/null; then
        print_error "pip3 is not installed. Please install pip3"
        exit 1
    fi
    
    print_success "All requirements are satisfied"
}

# Install frontend dependencies
install_frontend() {
    print_status "Installing frontend dependencies..."
    cd apps/web
    
    if [ ! -d "node_modules" ]; then
        npm install
        print_success "Frontend dependencies installed"
    else
        print_status "Frontend dependencies already installed"
    fi
    
    cd ../..
}

# Install backend dependencies
install_backend() {
    print_status "Installing backend dependencies..."
    cd apps/api
    
    # Check if virtual environment exists
    if [ ! -d "venv" ]; then
        print_status "Creating virtual environment..."
        python3 -m venv venv
    fi
    
    # Activate virtual environment
    source venv/bin/activate
    
    # Install dependencies
    pip install -r requirements.txt
    
    print_success "Backend dependencies installed"
    cd ../..
}

# Setup environment files
setup_env() {
    print_status "Setting up environment files..."
    
    # Frontend environment
    if [ ! -f "apps/web/.env.local" ]; then
        print_status "Creating frontend environment file..."
        cp apps/web/env.example apps/web/.env.local
        print_warning "Please edit apps/web/.env.local with your configuration"
    fi
    
    # Backend environment
    if [ ! -f "apps/api/.env" ]; then
        print_status "Creating backend environment file..."
        cp apps/api/env.example apps/api/.env
        print_warning "Please edit apps/api/.env with your configuration"
    fi
}

# Start backend server
start_backend() {
    print_status "Starting backend server..."
    cd apps/api
    
    # Activate virtual environment
    source venv/bin/activate
    
    # Start FastAPI server
    uvicorn main:app --reload --host 0.0.0.0 --port 8000 &
    BACKEND_PID=$!
    
    print_success "Backend server started on http://localhost:8000"
    cd ../..
}

# Start frontend server
start_frontend() {
    print_status "Starting frontend server..."
    cd apps/web
    
    # Start Next.js development server
    npm run dev &
    FRONTEND_PID=$!
    
    print_success "Frontend server started on http://localhost:3000"
    cd ../..
}

# Cleanup function
cleanup() {
    print_status "Shutting down servers..."
    
    if [ ! -z "$BACKEND_PID" ]; then
        kill $BACKEND_PID 2>/dev/null || true
        print_status "Backend server stopped"
    fi
    
    if [ ! -z "$FRONTEND_PID" ]; then
        kill $FRONTEND_PID 2>/dev/null || true
        print_status "Frontend server stopped"
    fi
    
    exit 0
}

# Main function
main() {
    print_status "Starting SentinelMesh AI development environment..."
    
    # Check requirements
    check_requirements
    
    # Setup environment
    setup_env
    
    # Install dependencies
    install_frontend
    install_backend
    
    # Set up signal handlers for cleanup
    trap cleanup SIGINT SIGTERM
    
    # Start servers
    start_backend
    sleep 2  # Give backend time to start
    start_frontend
    
    print_success "Development environment is ready!"
    print_status "Frontend: http://localhost:3000"
    print_status "Backend API: http://localhost:8000"
    print_status "API Documentation: http://localhost:8000/docs"
    print_status ""
    print_status "Press Ctrl+C to stop all servers"
    
    # Wait for user to stop
    wait
}

# Run main function
main "$@"
