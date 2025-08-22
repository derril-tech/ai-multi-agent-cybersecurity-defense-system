# Repository Map - SentinelMesh AI

## Overview
This repository contains the complete SentinelMesh AI Multi-Agent Cybersecurity Defense System, a comprehensive platform that unifies Web2 and Web3 security monitoring with AI-powered threat detection and response.

## Project Structure

```
ai-multi-agent-cybersecurity-defense-system/
├── apps/                          # Main application directories
│   ├── web/                       # Next.js 14 Frontend Application
│   │   ├── app/                   # Next.js App Router pages
│   │   │   ├── (auth)/            # Authentication pages
│   │   │   ├── dashboard/         # Main dashboard interface
│   │   │   ├── alerts/            # Alert management
│   │   │   ├── incidents/         # Incident response
│   │   │   ├── contracts/         # Smart contract analysis
│   │   │   ├── playbooks/         # Response playbooks
│   │   │   └── intel/             # Intelligence hub
│   │   ├── components/            # Reusable React components
│   │   │   ├── ui/                # Base UI components
│   │   │   ├── forms/             # Form components
│   │   │   ├── charts/            # Data visualization
│   │   │   └── layout/            # Layout components
│   │   ├── lib/                   # Utility libraries
│   │   ├── hooks/                 # Custom React hooks
│   │   ├── types/                 # TypeScript type definitions
│   │   └── styles/                # Global styles and themes
│   │
│   └── api/                       # FastAPI Backend Application
│       ├── app/                   # Main application code
│       │   ├── api/               # API endpoints
│       │   │   └── v1/            # API version 1
│       │   │       ├── endpoints/ # Individual endpoint modules
│       │   │       └── api.py     # Main API router
│       │   ├── core/              # Core application modules
│       │   │   ├── config.py      # Configuration settings
│       │   │   ├── database.py    # Database setup
│       │   │   ├── security.py    # Authentication & authorization
│       │   │   └── logging.py     # Logging configuration
│       │   ├── models/            # Database models
│       │   ├── schemas/           # Pydantic schemas
│       │   ├── services/          # Business logic services
│       │   └── utils/             # Utility functions
│       ├── alembic/               # Database migrations
│       └── tests/                 # Backend tests
│
├── packages/                      # Shared packages and libraries
│   ├── ui/                        # Shared UI component library
│   ├── workflows/                 # LangGraph workflow definitions
│   ├── agents/                    # CrewAI agent definitions
│   ├── retrievers/                # LangChain retrieval tools
│   ├── connectors/                # External service connectors
│   │   ├── siem/                  # SIEM integrations
│   │   ├── edr/                   # EDR integrations
│   │   ├── cloud/                 # Cloud provider integrations
│   │   ├── blockchain/            # Blockchain integrations
│   │   └── itsm/                  # ITSM integrations
│   └── lib/                       # Shared utilities and types
│
├── infra/                         # Infrastructure and deployment
│   ├── docker/                    # Docker configurations
│   ├── kubernetes/                # Kubernetes manifests
│   ├── terraform/                 # Infrastructure as Code
│   └── scripts/                   # Deployment scripts
│
├── docs/                          # Documentation
│   ├── CLAUDE.md                  # AI collaboration guidelines
│   ├── API_SPEC.md                # API specification
│   ├── REPO_MAP.md                # This file
│   └── PROMPT_DECLARATION.md      # Project requirements
│
└── tests/                         # End-to-end tests
    ├── e2e/                       # Playwright E2E tests
    ├── integration/               # Integration tests
    └── performance/               # Performance tests
```

## Directory Purposes

### Frontend (`apps/web/`)
- **Next.js 14** with App Router for modern React development
- **TypeScript** for type safety
- **Tailwind CSS** for styling with custom cybersecurity theme
- **Component-based architecture** for reusability
- **Real-time updates** via WebSocket connections
- **Responsive design** for all device types

### Backend (`apps/api/`)
- **FastAPI** for high-performance async API
- **SQLAlchemy 2.0** with async support
- **PostgreSQL + pgvector** for vector similarity search
- **Redis** for caching and job queues
- **JWT authentication** with role-based access control
- **WebSocket support** for real-time communication

### Shared Packages (`packages/`)
- **UI Library**: Reusable components across frontend
- **Workflows**: LangGraph state machines for AI orchestration
- **Agents**: CrewAI role definitions for specialized tasks
- **Retrievers**: LangChain tools for RAG and data retrieval
- **Connectors**: External service integrations
- **Shared Library**: Common utilities and type definitions

### Infrastructure (`infra/`)
- **Docker**: Containerization for consistent deployment
- **Kubernetes**: Orchestration for production scaling
- **Terraform**: Infrastructure as Code for cloud resources
- **Scripts**: Automated deployment and maintenance

### Documentation (`docs/`)
- **CLAUDE.md**: AI collaboration guidelines and coding standards
- **API_SPEC.md**: Complete API documentation and schemas
- **REPO_MAP.md**: This structural overview
- **PROMPT_DECLARATION.md**: Project requirements and specifications

## Key Features by Directory

### Security Features
- **Authentication**: JWT with MFA support
- **Authorization**: Role-based access control (RBAC)
- **Audit Logging**: Immutable audit trails
- **Data Encryption**: At-rest and in-transit encryption
- **Rate Limiting**: API protection against abuse

### AI/ML Integration
- **LangGraph**: Deterministic workflow orchestration
- **CrewAI**: Multi-agent collaboration
- **LangChain**: Tool integration and RAG
- **Vector Search**: pgvector for similarity matching
- **Explainable AI**: All decisions include rationale

### Blockchain Integration
- **Multi-chain Support**: Ethereum, Polygon, Arbitrum, etc.
- **Smart Contract Analysis**: Static and dynamic analysis
- **On-chain Monitoring**: Mempool and transaction monitoring
- **DeFi Protection**: Flash loan and rug pull detection

### Monitoring & Observability
- **Structured Logging**: JSON logs with correlation IDs
- **Metrics**: Prometheus metrics for monitoring
- **Tracing**: OpenTelemetry for distributed tracing
- **Health Checks**: Comprehensive health monitoring
- **Alerting**: Integration with monitoring systems

## Development Workflow

### Local Development
1. **Frontend**: `cd apps/web && npm run dev`
2. **Backend**: `cd apps/api && uvicorn main:app --reload`
3. **Database**: PostgreSQL with pgvector extension
4. **Redis**: For caching and job queues

### Testing Strategy
- **Unit Tests**: Jest for frontend, pytest for backend
- **Integration Tests**: API endpoint testing
- **E2E Tests**: Playwright for user journey testing
- **Performance Tests**: Load testing with realistic scenarios

### Deployment Pipeline
- **CI/CD**: GitHub Actions for automated testing
- **Staging**: Automated deployment to staging environment
- **Production**: Manual approval with rollback capabilities
- **Monitoring**: Real-time monitoring and alerting

## Security Considerations

### Code Security
- **Dependency Scanning**: Automated vulnerability detection
- **Code Analysis**: Static analysis for security issues
- **Secret Management**: Environment-based secret handling
- **Input Validation**: Comprehensive input sanitization

### Infrastructure Security
- **Network Security**: VPC and firewall configurations
- **Access Control**: Least privilege principle
- **Data Protection**: Encryption and backup strategies
- **Compliance**: SOC 2, ISO 27001 alignment

## Performance Targets

### Frontend
- **Lighthouse Score**: ≥95 for all metrics
- **Bundle Size**: <500KB initial load
- **Time to Interactive**: <3 seconds
- **Accessibility**: WCAG 2.1 AA compliance

### Backend
- **API Response Time**: <500ms for 95th percentile
- **Database Queries**: <100ms for complex queries
- **Concurrent Users**: 10,000+ simultaneous users
- **Uptime**: 99.9% availability

## Maintenance and Operations

### Monitoring
- **Application Metrics**: Response times, error rates
- **Infrastructure Metrics**: CPU, memory, disk usage
- **Business Metrics**: MTTD, MTTR, detection accuracy
- **Security Metrics**: Threat detection, false positive rates

### Backup and Recovery
- **Database Backups**: Point-in-time recovery
- **Application Backups**: Configuration and data backups
- **Disaster Recovery**: Multi-region failover capability
- **Testing**: Regular backup restoration testing

This repository structure provides a solid foundation for building and maintaining a production-ready cybersecurity defense system with AI capabilities.
