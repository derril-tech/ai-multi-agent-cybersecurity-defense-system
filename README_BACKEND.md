# SentinelMesh AI Backend

## Overview
The backend API for the SentinelMesh AI Multi-Agent Cybersecurity Defense System, built with FastAPI, PostgreSQL, and Redis.

## Features
- **High Performance**: FastAPI with async support
- **Database**: PostgreSQL with pgvector for vector similarity search
- **Caching**: Redis for caching and job queues
- **Authentication**: JWT with role-based access control
- **AI Integration**: LangGraph, CrewAI, and LangChain
- **Real-time**: WebSocket support for live updates
- **Security**: Comprehensive security measures and audit logging

## Tech Stack
- **Framework**: FastAPI with async support
- **Language**: Python 3.11+
- **Database**: PostgreSQL with pgvector extension
- **Cache**: Redis
- **ORM**: SQLAlchemy 2.0 with async support
- **Authentication**: JWT with bcrypt
- **AI/ML**: LangGraph, CrewAI, LangChain
- **Monitoring**: OpenTelemetry, Prometheus
- **Testing**: pytest with async support

## Prerequisites
- Python 3.11+
- PostgreSQL 14+ with pgvector extension
- Redis 6+
- Virtual environment (recommended)

## Quick Start

### 1. Install Dependencies
```bash
cd apps/api
pip install -r requirements.txt
```

### 2. Environment Setup
```bash
# Copy environment template
cp env.example .env

# Edit .env with your configuration
# See env.example for required variables
```

### 3. Database Setup
```bash
# Install PostgreSQL and pgvector extension
# Create database
createdb sentinelmesh

# Run migrations (when available)
alembic upgrade head
```

### 4. Start Development Server
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`
API documentation at `http://localhost:8000/docs`

## Available Scripts

### Development
```bash
uvicorn main:app --reload          # Start development server
python -m pytest                   # Run tests
python -m pytest --cov=app         # Run tests with coverage
black .                            # Format code
isort .                            # Sort imports
mypy app/                          # Type checking
```

### Database
```bash
alembic revision --autogenerate     # Generate migration
alembic upgrade head               # Apply migrations
alembic downgrade -1               # Rollback migration
```

## Project Structure

```
apps/api/
├── app/                           # Main application code
│   ├── api/                       # API endpoints
│   │   └── v1/                    # API version 1
│   │       ├── endpoints/         # Individual endpoint modules
│   │       │   ├── auth.py        # Authentication endpoints
│   │       │   ├── alerts.py      # Alert management
│   │       │   ├── incidents.py   # Incident management
│   │       │   ├── playbooks.py   # Response playbooks
│   │       │   ├── contracts.py   # Smart contract analysis
│   │       │   └── intel.py       # Intelligence hub
│   │       └── api.py             # Main API router
│   ├── core/                      # Core application modules
│   │   ├── config.py              # Configuration settings
│   │   ├── database.py            # Database setup
│   │   ├── security.py            # Authentication & authorization
│   │   └── logging.py             # Logging configuration
│   ├── models/                    # Database models
│   │   ├── user.py                # User model
│   │   ├── alert.py               # Alert model
│   │   ├── incident.py            # Incident model
│   │   └── ...
│   ├── schemas/                   # Pydantic schemas
│   │   ├── user.py                # User schemas
│   │   ├── alert.py               # Alert schemas
│   │   └── ...
│   ├── services/                  # Business logic services
│   │   ├── auth_service.py        # Authentication service
│   │   ├── alert_service.py       # Alert processing
│   │   ├── ai_service.py          # AI agent orchestration
│   │   └── ...
│   └── utils/                     # Utility functions
├── alembic/                       # Database migrations
├── tests/                         # Test files
├── main.py                        # Application entry point
└── requirements.txt               # Python dependencies
```

## API Endpoints

### Authentication
- `POST /api/v1/auth/login` - User login
- `POST /api/v1/auth/logout` - User logout
- `POST /api/v1/auth/refresh` - Refresh token
- `POST /api/v1/auth/register` - User registration

### Alerts
- `GET /api/v1/alerts` - List alerts
- `GET /api/v1/alerts/{id}` - Get alert details
- `POST /api/v1/alerts` - Create alert
- `PATCH /api/v1/alerts/{id}` - Update alert

### Incidents
- `GET /api/v1/incidents` - List incidents
- `GET /api/v1/incidents/{id}` - Get incident details
- `POST /api/v1/incidents` - Create incident
- `PATCH /api/v1/incidents/{id}` - Update incident

### Playbooks
- `GET /api/v1/playbooks` - List playbooks
- `GET /api/v1/playbooks/{id}` - Get playbook details
- `POST /api/v1/playbooks/{id}/execute` - Execute playbook

### Smart Contracts
- `POST /api/v1/contracts/scan` - Scan contract
- `GET /api/v1/contracts/{address}` - Get contract details
- `GET /api/v1/contracts/{address}/monitor` - Monitor contract

### Intelligence
- `GET /api/v1/intel/search` - Search intelligence
- `POST /api/v1/intel/ioc` - Submit IOC
- `GET /api/v1/intel/feeds` - Get intelligence feeds

## Database Models

### Core Entities
```python
# User management
class User(Base):
    id: str
    email: str
    password_hash: str
    role: UserRole
    permissions: List[str]
    created_at: datetime
    last_login: datetime

# Security entities
class Alert(Base):
    id: str
    title: str
    description: str
    severity: AlertSeverity
    status: AlertStatus
    source: AlertSource
    evidence: JSON
    created_at: datetime

class Incident(Base):
    id: str
    title: str
    description: str
    priority: IncidentPriority
    status: IncidentStatus
    assignee_id: str
    created_at: datetime

# Blockchain entities
class Contract(Base):
    id: str
    address: str
    chain_id: int
    bytecode: str
    abi: JSON
    scan_results: JSON
    created_at: datetime
```

## AI Integration

### LangGraph Workflows
```python
# Threat detection workflow
@define_graph()
def threat_detection_workflow():
    # 1. Ingest and normalize data
    # 2. Enrich with threat intelligence
    # 3. Analyze with AI agents
    # 4. Generate recommendations
    # 5. Execute approved actions
    pass
```

### CrewAI Agents
```python
# Specialized security agents
class ThreatTriageAgent(Agent):
    """Agent for triaging security alerts"""
    pass

class IncidentCommanderAgent(Agent):
    """Agent for coordinating incident response"""
    pass

class ContractAuditorAgent(Agent):
    """Agent for smart contract analysis"""
    pass
```

### LangChain Tools
```python
# Retrieval and analysis tools
class ThreatIntelligenceTool(BaseTool):
    """Tool for querying threat intelligence"""
    pass

class BlockchainAnalysisTool(BaseTool):
    """Tool for blockchain transaction analysis"""
    pass
```

## Configuration

### Environment Variables
```bash
# Required
DATABASE_URL=postgresql://user:password@localhost/sentinelmesh
REDIS_URL=redis://localhost:6379
SECRET_KEY=your-super-secret-key

# AI Services
OPENAI_API_KEY=your-openai-api-key
ANTHROPIC_API_KEY=your-anthropic-api-key

# Blockchain
ETHEREUM_RPC_URL=https://mainnet.infura.io/v3/your-project-id
POLYGON_RPC_URL=https://polygon-rpc.com

# External Services
SIEM_CONFIG={"splunk_url":"","elastic_url":""}
CLOUD_CONFIG={"aws_region":"","azure_tenant":""}
```

## Security Features

### Authentication & Authorization
- JWT-based authentication
- Role-based access control (RBAC)
- Multi-factor authentication (MFA)
- Session management
- Password hashing with bcrypt

### Data Protection
- Input validation with Pydantic
- SQL injection prevention
- XSS protection
- CSRF protection
- Rate limiting

### Audit Logging
- Comprehensive audit trails
- Immutable log records
- User action tracking
- Security event logging

## Monitoring & Observability

### Logging
```python
# Structured logging with correlation IDs
logger.info("Alert processed", 
    alert_id=alert.id,
    severity=alert.severity,
    correlation_id=correlation_id
)
```

### Metrics
- API response times
- Database query performance
- Error rates
- User activity metrics
- AI agent performance

### Health Checks
- Database connectivity
- Redis connectivity
- External service health
- AI model availability

## Testing

### Unit Tests
```python
# Test API endpoints
def test_create_alert():
    response = client.post("/api/v1/alerts", json=alert_data)
    assert response.status_code == 201
    assert response.json()["title"] == alert_data["title"]

# Test services
def test_alert_service():
    alert = await alert_service.create_alert(alert_data)
    assert alert.severity == AlertSeverity.HIGH
```

### Integration Tests
- Database operations
- External API integrations
- AI agent workflows
- End-to-end scenarios

### Performance Tests
- API response times
- Database query performance
- Concurrent user load
- Memory usage

## Deployment

### Docker Deployment
```dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Production Considerations
- Use Gunicorn with multiple workers
- Set up load balancing
- Configure SSL/TLS
- Implement backup strategies
- Set up monitoring and alerting

## Development Guidelines

### Code Standards
- Use Python 3.11+ features
- Follow PEP 8 style guidelines
- Use type hints for all functions
- Implement comprehensive error handling
- Add docstrings for all functions and classes

### Database Guidelines
- Use SQLAlchemy 2.0 async patterns
- Implement proper database migrations
- Use connection pooling
- Implement proper indexing
- Use transactions for data consistency

### API Guidelines
- Follow RESTful principles
- Use proper HTTP status codes
- Implement comprehensive error responses
- Add request/response validation
- Use pagination for large datasets

## Troubleshooting

### Common Issues

1. **Database Connection Issues**
   - Check DATABASE_URL format
   - Verify PostgreSQL is running
   - Check pgvector extension is installed

2. **Redis Connection Issues**
   - Verify Redis is running
   - Check REDIS_URL format
   - Test Redis connectivity

3. **AI Service Issues**
   - Verify API keys are set
   - Check API rate limits
   - Test service connectivity

4. **Performance Issues**
   - Check database query performance
   - Monitor Redis memory usage
   - Review API response times

## Contributing

1. Follow the coding standards
2. Add tests for new features
3. Update documentation
4. Ensure security compliance
5. Test thoroughly before committing

## Support

For issues and questions:
- Check the troubleshooting section
- Review the API documentation
- Check the project documentation
- Consult the development team
