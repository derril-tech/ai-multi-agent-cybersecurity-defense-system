#!/bin/bash

# SentinelMesh AI Deployment Script
set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Configuration
ENVIRONMENT=${1:-development}
DOCKER_REGISTRY=${DOCKER_REGISTRY:-ghcr.io}
IMAGE_TAG=${IMAGE_TAG:-latest}
NAMESPACE=${NAMESPACE:-sentinelmesh}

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

# Function to check prerequisites
check_prerequisites() {
    print_status "Checking prerequisites..."
    
    # Check if Docker is installed
    if ! command -v docker &> /dev/null; then
        print_error "Docker is not installed. Please install Docker first."
        exit 1
    fi
    
    # Check if Docker Compose is installed
    if ! command -v docker-compose &> /dev/null; then
        print_error "Docker Compose is not installed. Please install Docker Compose first."
        exit 1
    fi
    
    # Check if kubectl is installed (for Kubernetes deployment)
    if [ "$ENVIRONMENT" = "production" ] || [ "$ENVIRONMENT" = "staging" ]; then
        if ! command -v kubectl &> /dev/null; then
            print_error "kubectl is not installed. Please install kubectl first."
            exit 1
        fi
    fi
    
    print_success "Prerequisites check passed"
}

# Function to build Docker images
build_images() {
    print_status "Building Docker images..."
    
    # Build API image
    print_status "Building API image..."
    docker build -t $DOCKER_REGISTRY/sentinelmesh/api:$IMAGE_TAG --target production .
    
    # Build Web image
    print_status "Building Web image..."
    docker build -t $DOCKER_REGISTRY/sentinelmesh/web:$IMAGE_TAG --target production .
    
    print_success "Docker images built successfully"
}

# Function to push Docker images
push_images() {
    if [ "$ENVIRONMENT" = "production" ] || [ "$ENVIRONMENT" = "staging" ]; then
        print_status "Pushing Docker images to registry..."
        
        # Push API image
        docker push $DOCKER_REGISTRY/sentinelmesh/api:$IMAGE_TAG
        
        # Push Web image
        docker push $DOCKER_REGISTRY/sentinelmesh/web:$IMAGE_TAG
        
        print_success "Docker images pushed successfully"
    fi
}

# Function to deploy with Docker Compose
deploy_docker_compose() {
    print_status "Deploying with Docker Compose..."
    
    # Create .env file if it doesn't exist
    if [ ! -f .env ]; then
        print_warning ".env file not found. Creating from .env.example..."
        cp .env.example .env
        print_warning "Please update .env file with your configuration before continuing."
        read -p "Press Enter to continue..."
    fi
    
    # Start services
    docker-compose up -d
    
    # Wait for services to be ready
    print_status "Waiting for services to be ready..."
    sleep 30
    
    # Check service health
    check_service_health
    
    print_success "Docker Compose deployment completed"
}

# Function to deploy to Kubernetes
deploy_kubernetes() {
    print_status "Deploying to Kubernetes..."
    
    # Create namespace if it doesn't exist
    kubectl create namespace $NAMESPACE --dry-run=client -o yaml | kubectl apply -f -
    
    # Apply Kubernetes manifests
    kubectl apply -f infra/kubernetes/namespace.yaml
    kubectl apply -f infra/kubernetes/configmap.yaml
    kubectl apply -f infra/kubernetes/secrets.yaml
    kubectl apply -f infra/kubernetes/deployment.yaml
    kubectl apply -f infra/kubernetes/service.yaml
    kubectl apply -f infra/kubernetes/ingress.yaml
    
    # Wait for deployments to be ready
    print_status "Waiting for deployments to be ready..."
    kubectl rollout status deployment/sentinelmesh-api -n $NAMESPACE
    kubectl rollout status deployment/sentinelmesh-web -n $NAMESPACE
    
    # Check service health
    check_service_health
    
    print_success "Kubernetes deployment completed"
}

# Function to check service health
check_service_health() {
    print_status "Checking service health..."
    
    if [ "$ENVIRONMENT" = "development" ]; then
        # Check Docker Compose services
        if curl -f http://localhost:8000/health > /dev/null 2>&1; then
            print_success "API service is healthy"
        else
            print_error "API service is not responding"
            exit 1
        fi
        
        if curl -f http://localhost:3000 > /dev/null 2>&1; then
            print_success "Web service is healthy"
        else
            print_error "Web service is not responding"
            exit 1
        fi
    else
        # Check Kubernetes services
        API_URL=$(kubectl get service sentinelmesh-api -n $NAMESPACE -o jsonpath='{.status.loadBalancer.ingress[0].ip}')
        WEB_URL=$(kubectl get service sentinelmesh-web -n $NAMESPACE -o jsonpath='{.status.loadBalancer.ingress[0].ip}')
        
        if curl -f http://$API_URL:8000/health > /dev/null 2>&1; then
            print_success "API service is healthy"
        else
            print_error "API service is not responding"
            exit 1
        fi
        
        if curl -f http://$WEB_URL:3000 > /dev/null 2>&1; then
            print_success "Web service is healthy"
        else
            print_error "Web service is not responding"
            exit 1
        fi
    fi
}

# Function to run database migrations
run_migrations() {
    print_status "Running database migrations..."
    
    if [ "$ENVIRONMENT" = "development" ]; then
        docker-compose exec api alembic upgrade head
    else
        kubectl exec deployment/sentinelmesh-api -n $NAMESPACE -- alembic upgrade head
    fi
    
    print_success "Database migrations completed"
}

# Function to show deployment status
show_status() {
    print_status "Deployment Status:"
    
    if [ "$ENVIRONMENT" = "development" ]; then
        echo "Environment: Development"
        echo "API URL: http://localhost:8000"
        echo "Web URL: http://localhost:3000"
        echo "Database: http://localhost:5432"
        echo "Redis: http://localhost:6379"
        
        echo ""
        echo "Service Status:"
        docker-compose ps
    else
        echo "Environment: $ENVIRONMENT"
        echo "Namespace: $NAMESPACE"
        
        echo ""
        echo "Pod Status:"
        kubectl get pods -n $NAMESPACE
        
        echo ""
        echo "Service Status:"
        kubectl get services -n $NAMESPACE
        
        echo ""
        echo "Deployment Status:"
        kubectl get deployments -n $NAMESPACE
    fi
}

# Function to show help
show_help() {
    echo "SentinelMesh AI Deployment Script"
    echo ""
    echo "Usage:"
    echo "  $0 [ENVIRONMENT] [OPTIONS]"
    echo ""
    echo "Environments:"
    echo "  development  Deploy to local development environment (default)"
    echo "  staging      Deploy to staging environment"
    echo "  production   Deploy to production environment"
    echo ""
    echo "Options:"
    echo "  --build      Build Docker images before deployment"
    echo "  --push       Push Docker images to registry"
    echo "  --migrate    Run database migrations"
    echo "  --status     Show deployment status"
    echo "  --help       Show this help message"
    echo ""
    echo "Examples:"
    echo "  $0                    # Deploy to development"
    echo "  $0 staging --build    # Build and deploy to staging"
    echo "  $0 production --push  # Push images and deploy to production"
}

# Main script logic
main() {
    # Parse command line arguments
    BUILD_IMAGES=false
    PUSH_IMAGES=false
    RUN_MIGRATIONS=false
    SHOW_STATUS=false
    
    while [[ $# -gt 0 ]]; do
        case $1 in
            --build)
                BUILD_IMAGES=true
                shift
                ;;
            --push)
                PUSH_IMAGES=true
                shift
                ;;
            --migrate)
                RUN_MIGRATIONS=true
                shift
                ;;
            --status)
                SHOW_STATUS=true
                shift
                ;;
            --help|-h)
                show_help
                exit 0
                ;;
            *)
                ENVIRONMENT=$1
                shift
                ;;
        esac
    done
    
    # Validate environment
    case $ENVIRONMENT in
        development|staging|production)
            ;;
        *)
            print_error "Invalid environment: $ENVIRONMENT"
            show_help
            exit 1
            ;;
    esac
    
    print_status "Starting deployment to $ENVIRONMENT environment..."
    
    # Check prerequisites
    check_prerequisites
    
    # Build images if requested
    if [ "$BUILD_IMAGES" = true ]; then
        build_images
    fi
    
    # Push images if requested
    if [ "$PUSH_IMAGES" = true ]; then
        push_images
    fi
    
    # Deploy based on environment
    case $ENVIRONMENT in
        development)
            deploy_docker_compose
            ;;
        staging|production)
            deploy_kubernetes
            ;;
    esac
    
    # Run migrations if requested
    if [ "$RUN_MIGRATIONS" = true ]; then
        run_migrations
    fi
    
    # Show status if requested
    if [ "$SHOW_STATUS" = true ]; then
        show_status
    fi
    
    print_success "Deployment completed successfully!"
    print_status "Environment: $ENVIRONMENT"
    
    case $ENVIRONMENT in
        development)
            echo "Access your application at:"
            echo "  Frontend: http://localhost:3000"
            echo "  API: http://localhost:8000"
            echo "  API Docs: http://localhost:8000/docs"
            ;;
        staging)
            echo "Access your application at:"
            echo "  Frontend: https://staging.sentinelmesh.ai"
            echo "  API: https://api.staging.sentinelmesh.ai"
            ;;
        production)
            echo "Access your application at:"
            echo "  Frontend: https://sentinelmesh.ai"
            echo "  API: https://api.sentinelmesh.ai"
            ;;
    esac
}

# Run main function
main "$@"
