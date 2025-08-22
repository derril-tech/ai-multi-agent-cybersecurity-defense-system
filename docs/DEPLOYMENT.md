# 🚀 SentinelMesh AI Deployment Guide

This document provides comprehensive instructions for deploying the SentinelMesh AI system across different environments.

## 📋 Table of Contents

- [Prerequisites](#prerequisites)
- [Environment Setup](#environment-setup)
- [Docker Deployment](#docker-deployment)
- [Kubernetes Deployment](#kubernetes-deployment)
- [CI/CD Pipeline](#cicd-pipeline)
- [Monitoring & Observability](#monitoring--observability)
- [Performance Testing](#performance-testing)
- [Troubleshooting](#troubleshooting)

## 🔧 Prerequisites

### System Requirements

- **Docker**: Version 20.10 or higher
- **Docker Compose**: Version 2.0 or higher
- **Kubernetes**: Version 1.24 or higher (for production)
- **kubectl**: Latest version
- **Node.js**: Version 18 or higher
- **Python**: Version 3.11 or higher

### Required Services

- **PostgreSQL**: Version 15 or higher
- **Redis**: Version 7 or higher
- **Container Registry**: Docker Hub, GitHub Container Registry, or AWS ECR

## 🌍 Environment Setup

### Environment Variables

Create a `.env` file in the project root:

```bash
# Database Configuration
DATABASE_URL=postgresql://sentinelmesh:password@localhost:5432/sentinelmesh
POSTGRES_PASSWORD=secure_password
POSTGRES_USER=sentinelmesh
POSTGRES_DB=sentinelmesh

# Redis Configuration
REDIS_URL=redis://:redis_password@localhost:6379/0
REDIS_PASSWORD=redis_password

# JWT Configuration
SECRET_KEY=your-super-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=7

# AI Configuration
OPENAI_API_KEY=your-openai-api-key

# Application Configuration
ENVIRONMENT=production
LOG_LEVEL=INFO
CORS_ORIGINS=https://sentinelmesh.ai,https://www.sentinelmesh.ai

# Frontend Configuration
NEXT_PUBLIC_API_URL=https://api.sentinelmesh.ai
NEXT_PUBLIC_WS_URL=wss://api.sentinelmesh.ai
NODE_ENV=production

# Monitoring Configuration
PROMETHEUS_ENABLED=true
METRICS_PORT=9090
GRAFANA_PASSWORD=admin

# Security Configuration
RATE_LIMIT_REQUESTS=100
RATE_LIMIT_WINDOW=900
```

## 🐳 Docker Deployment

### Quick Start (Development)

```bash
# Clone the repository
git clone https://github.com/your-org/sentinelmesh-ai.git
cd sentinelmesh-ai

# Copy environment file
cp .env.example .env
# Edit .env with your configuration

# Start all services
docker-compose up -d

# Check service status
docker-compose ps

# View logs
docker-compose logs -f
```

### Production Deployment

```bash
# Build and deploy
./scripts/deploy.sh production --build --push --migrate

# Or manually:
# 1. Build images
docker build -t sentinelmesh/api:latest .
docker build -t sentinelmesh/web:latest .

# 2. Push to registry
docker push sentinelmesh/api:latest
docker push sentinelmesh/web:latest

# 3. Deploy with Docker Compose
docker-compose -f docker-compose.prod.yml up -d
```

### Docker Compose Services

The system includes the following services:

- **API**: FastAPI backend service
- **Web**: Next.js frontend service
- **PostgreSQL**: Primary database
- **Redis**: Caching and session storage
- **Nginx**: Reverse proxy and load balancer
- **Prometheus**: Metrics collection
- **Grafana**: Monitoring dashboards
- **Elasticsearch**: Log aggregation
- **Kibana**: Log visualization
- **Filebeat**: Log collection

## ☸️ Kubernetes Deployment

### Prerequisites

- Kubernetes cluster (1.24+)
- kubectl configured
- Helm (optional)
- Ingress controller (nginx-ingress)

### Deployment Steps

```bash
# 1. Create namespace and resources
kubectl apply -f infra/kubernetes/namespace.yaml

# 2. Create secrets
kubectl create secret generic sentinelmesh-secrets \
  --from-literal=secret-key=your-secret-key \
  --from-literal=openai-api-key=your-openai-key \
  --from-literal=postgres-password=secure-password \
  --from-literal=redis-password=redis-password \
  -n sentinelmesh

# 3. Create SSL certificates
kubectl create secret tls ssl-certificates \
  --cert=path/to/cert.pem \
  --key=path/to/key.pem \
  -n sentinelmesh

# 4. Deploy all resources
kubectl apply -f infra/kubernetes/

# 5. Check deployment status
kubectl get pods -n sentinelmesh
kubectl get services -n sentinelmesh
kubectl get deployments -n sentinelmesh
```

### Kubernetes Resources

- **Namespace**: `sentinelmesh`
- **ConfigMaps**: Application configuration
- **Secrets**: Sensitive data
- **Deployments**: API, Web, Nginx
- **StatefulSets**: PostgreSQL, Redis
- **Services**: Load balancers
- **Ingress**: External access
- **PersistentVolumeClaims**: Data storage

## 🔄 CI/CD Pipeline

### GitHub Actions Workflow

The CI/CD pipeline includes:

1. **Linting & Code Quality**
   - Python: ruff, black, mypy
   - Node.js: ESLint, Prettier, TypeScript

2. **Testing**
   - Unit tests (Python & Node.js)
   - Integration tests
   - E2E tests
   - Coverage reporting

3. **Security Scanning**
   - Trivy vulnerability scanner
   - Dependency scanning
   - Code security analysis

4. **Build & Push**
   - Multi-stage Docker builds
   - Image optimization
   - Registry push

5. **Deployment**
   - Staging deployment (develop branch)
   - Production deployment (main branch)
   - Automated rollbacks

6. **Performance Testing**
   - Load testing with Artillery
   - Performance metrics collection
   - SLA validation

### Pipeline Triggers

- **Push to develop**: Deploy to staging
- **Push to main**: Deploy to production
- **Pull Request**: Run tests and security scans

### Manual Deployment

```bash
# Deploy to staging
./scripts/deploy.sh staging --build --push

# Deploy to production
./scripts/deploy.sh production --build --push --migrate

# Check deployment status
./scripts/deploy.sh production --status
```

## 📊 Monitoring & Observability

### Metrics Collection

- **Prometheus**: System and application metrics
- **Grafana**: Visualization and dashboards
- **Custom Metrics**: Business KPIs and SLAs

### Logging

- **Elasticsearch**: Log storage and indexing
- **Kibana**: Log search and visualization
- **Filebeat**: Log collection and shipping
- **Structured Logging**: JSON format with correlation IDs

### Health Checks

```bash
# API Health Check
curl -f https://api.sentinelmesh.ai/health

# Web Health Check
curl -f https://sentinelmesh.ai

# Database Health Check
kubectl exec deployment/sentinelmesh-postgres -n sentinelmesh -- pg_isready

# Redis Health Check
kubectl exec deployment/sentinelmesh-redis -n sentinelmesh -- redis-cli ping
```

### Monitoring Dashboards

Access monitoring tools:

- **Grafana**: http://localhost:3001 (admin/admin)
- **Kibana**: http://localhost:5601
- **Prometheus**: http://localhost:9090

## 🧪 Performance Testing

### Load Testing

```bash
# Install Artillery
npm install -g artillery

# Run load tests
artillery run infra/testing/load-test.yml

# Run with custom configuration
artillery run --config infra/testing/load-test.yml --output results.json
```

### Performance Targets

- **API Response Time**: <500ms (95th percentile)
- **Database Queries**: <100ms (complex queries)
- **Concurrent Users**: 10,000+ simultaneous
- **Uptime**: 99.9% availability
- **Throughput**: 1000+ requests/second

### Stress Testing

```bash
# Run stress test
artillery run infra/testing/stress-test.yml

# Monitor system resources
kubectl top pods -n sentinelmesh
kubectl top nodes
```

## 🔧 Troubleshooting

### Common Issues

#### 1. Database Connection Issues

```bash
# Check database connectivity
kubectl exec deployment/sentinelmesh-api -n sentinelmesh -- pg_isready -h sentinelmesh-postgres

# Check database logs
kubectl logs deployment/sentinelmesh-postgres -n sentinelmesh

# Verify database credentials
kubectl get secret sentinelmesh-secrets -n sentinelmesh -o yaml
```

#### 2. Redis Connection Issues

```bash
# Check Redis connectivity
kubectl exec deployment/sentinelmesh-api -n sentinelmesh -- redis-cli -h sentinelmesh-redis ping

# Check Redis logs
kubectl logs deployment/sentinelmesh-redis -n sentinelmesh
```

#### 3. API Service Issues

```bash
# Check API logs
kubectl logs deployment/sentinelmesh-api -n sentinelmesh

# Check API health
kubectl exec deployment/sentinelmesh-api -n sentinelmesh -- curl -f http://localhost:8000/health

# Restart API service
kubectl rollout restart deployment/sentinelmesh-api -n sentinelmesh
```

#### 4. Frontend Issues

```bash
# Check frontend logs
kubectl logs deployment/sentinelmesh-web -n sentinelmesh

# Check frontend health
kubectl exec deployment/sentinelmesh-web -n sentinelmesh -- curl -f http://localhost:3000

# Restart frontend service
kubectl rollout restart deployment/sentinelmesh-web -n sentinelmesh
```

### Debug Commands

```bash
# Get pod details
kubectl describe pod <pod-name> -n sentinelmesh

# Check resource usage
kubectl top pods -n sentinelmesh

# Check events
kubectl get events -n sentinelmesh --sort-by='.lastTimestamp'

# Port forward for debugging
kubectl port-forward deployment/sentinelmesh-api 8000:8000 -n sentinelmesh
```

### Rollback Procedures

```bash
# Rollback to previous deployment
kubectl rollout undo deployment/sentinelmesh-api -n sentinelmesh
kubectl rollout undo deployment/sentinelmesh-web -n sentinelmesh

# Check rollback status
kubectl rollout status deployment/sentinelmesh-api -n sentinelmesh
kubectl rollout status deployment/sentinelmesh-web -n sentinelmesh

# Rollback to specific revision
kubectl rollout undo deployment/sentinelmesh-api --to-revision=2 -n sentinelmesh
```

## 📈 Scaling

### Horizontal Pod Autoscaling

```bash
# Create HPA for API
kubectl apply -f infra/kubernetes/hpa-api.yaml

# Create HPA for Web
kubectl apply -f infra/kubernetes/hpa-web.yaml

# Check HPA status
kubectl get hpa -n sentinelmesh
```

### Database Scaling

```bash
# Scale PostgreSQL
kubectl scale statefulset sentinelmesh-postgres --replicas=3 -n sentinelmesh

# Scale Redis
kubectl scale statefulset sentinelmesh-redis --replicas=3 -n sentinelmesh
```

## 🔒 Security

### Security Best Practices

1. **Secrets Management**
   - Use Kubernetes secrets for sensitive data
   - Rotate secrets regularly
   - Use external secret managers (HashiCorp Vault, AWS Secrets Manager)

2. **Network Security**
   - Use network policies
   - Implement service mesh (Istio)
   - Enable TLS everywhere

3. **Container Security**
   - Scan images for vulnerabilities
   - Use minimal base images
   - Run containers as non-root users

4. **Access Control**
   - Implement RBAC
   - Use service accounts
   - Enable audit logging

### Security Scanning

```bash
# Run Trivy scan
trivy image sentinelmesh/api:latest

# Run Snyk scan
snyk test --docker sentinelmesh/api:latest

# Run OWASP ZAP scan
zap-baseline.py -t https://sentinelmesh.ai
```

## 📞 Support

For deployment issues:

1. Check the troubleshooting section
2. Review logs and metrics
3. Consult the monitoring dashboards
4. Contact the DevOps team
5. Create an issue in the repository

### Useful Commands

```bash
# Get all resources in namespace
kubectl get all -n sentinelmesh

# Check resource quotas
kubectl describe resourcequota -n sentinelmesh

# Check persistent volumes
kubectl get pv,pvc -n sentinelmesh

# Check ingress status
kubectl get ingress -n sentinelmesh

# Check service endpoints
kubectl get endpoints -n sentinelmesh
```
