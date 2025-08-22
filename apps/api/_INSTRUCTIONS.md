# Backend Development Instructions - SentinelMesh AI

## Overview
This directory contains the FastAPI backend application for the SentinelMesh AI Multi-Agent Cybersecurity Defense System.

## Architecture
- **Framework**: FastAPI with async support
- **Language**: Python 3.11+
- **Database**: PostgreSQL with pgvector extension
- **Cache**: Redis for caching and job queues
- **Authentication**: JWT with role-based access control
- **AI Integration**: LangGraph, CrewAI, LangChain

## TODO Markers

### 🔴 HIGH PRIORITY - Core Features
- [ ] **Authentication & Authorization**
  - [ ] JWT token generation and validation
  - [ ] User registration and login
  - [ ] Role-based access control (RBAC)
  - [ ] MFA support
  - [ ] Session management
  - [ ] Password reset functionality

- [ ] **Database Models & Migrations**
  - [ ] User model with roles and permissions
  - [ ] Alert model with evidence and metadata
  - [ ] Incident model with timeline and actions
  - [ ] Playbook model with steps and approvals
  - [ ] Contract model with scan results
  - [ ] Indicator model for IOCs
  - [ ] Audit log model for compliance

- [ ] **Core API Endpoints**
  - [ ] Authentication endpoints (/auth/*)
  - [ ] Alert management endpoints (/alerts/*)
  - [ ] Incident management endpoints (/incidents/*)
  - [ ] Playbook endpoints (/playbooks/*)
  - [ ] Contract analysis endpoints (/contracts/*)
  - [ ] Intelligence endpoints (/intel/*)

- [ ] **Data Ingestion Pipeline**
  - [ ] SIEM log ingestion
  - [ ] EDR event processing
  - [ ] Cloud log aggregation
  - [ ] Blockchain transaction monitoring
  - [ ] Real-time data normalization

### 🟡 MEDIUM PRIORITY - Advanced Features
- [ ] **AI Agent Integration**
  - [ ] LangGraph workflow orchestration
  - [ ] CrewAI agent definitions
  - [ ] LangChain tool integration
  - [ ] RAG implementation with pgvector
  - [ ] AI-powered threat analysis

- [ ] **Smart Contract Analysis**
  - [ ] Static analysis integration (Slither, Mythril)
  - [ ] SWC vulnerability mapping
  - [ ] Contract risk scoring
  - [ ] Bytecode analysis
  - [ ] Upgrade safety checks

- [ ] **Response Orchestration**
  - [ ] Playbook execution engine
  - [ ] Action approval workflow
  - [ ] Automated response actions
  - [ ] Rollback mechanisms
  - [ ] Integration with external tools

- [ ] **Real-time Features**
  - [ ] WebSocket implementation
  - [ ] Live alert streaming
  - [ ] Incident updates
  - [ ] Simulation progress tracking
  - [ ] Real-time collaboration

### 🟢 LOW PRIORITY - Enhancement Features
- [ ] **Advanced Analytics**
  - [ ] MTTD/MTTR calculations
  - [ ] Threat trend analysis
  - [ ] Performance metrics
  - [ ] Predictive analytics
  - [ ] Machine learning models

- [ ] **Integration Connectors**
  - [ ] SIEM integrations (Splunk, Elastic)
  - [ ] EDR integrations (CrowdStrike, SentinelOne)
  - [ ] Cloud provider APIs (AWS, Azure, GCP)
  - [ ] Blockchain RPC providers
  - [ ] ITSM integrations (ServiceNow, Jira)

- [ ] **Compliance & Reporting**
  - [ ] Audit log generation
  - [ ] Compliance reporting (SOC 2, ISO 27001)
  - [ ] Data retention policies
  - [ ] Export functionality
  - [ ] Regulatory compliance checks

## Database Schema

### Core Tables
```sql
-- Users and authentication
users (id, email, password_hash, role, permissions, created_at, last_login)
organizations (id, name, settings, created_at)
user_sessions (id, user_id, token, expires_at, created_at)

-- Security entities
alerts (id, title, description, severity, status, source, evidence, created_at)
incidents (id, title, description, priority, status, assignee_id, created_at)
playbooks (id, name, description, steps, approvals, created_at)
actions (id, type, parameters, status, approved_by, executed_at)

-- Blockchain and contracts
contracts (id, address, chain_id, bytecode, abi, scan_results, created_at)
addresses (id, address, chain_id, tags, risk_score, created_at)
transactions (id, hash, contract_id, from_address, to_address, value, created_at)

-- Intelligence and indicators
indicators (id, type, value, context, confidence, first_seen, created_at)
ttp_knowledge (id, technique_id, description, examples, created_at)
intelligence_feeds (id, name, url, last_updated, created_at)

-- Audit and compliance
audit_logs (id, user_id, action, resource, details, timestamp)
```

## API Structure

### Endpoint Organization
```
/api/v1/
├── auth/                    # Authentication endpoints
│   ├── login
│   ├── logout
│   ├── refresh
│   └── register
├── alerts/                  # Alert management
│   ├── GET /               # List alerts
│   ├── GET /{id}           # Get alert details
│   ├── POST /              # Create alert
│   └── PATCH /{id}         # Update alert
├── incidents/               # Incident management
│   ├── GET /               # List incidents
│   ├── GET /{id}           # Get incident details
│   ├── POST /              # Create incident
│   └── PATCH /{id}         # Update incident
├── playbooks/               # Response playbooks
│   ├── GET /               # List playbooks
│   ├── GET /{id}           # Get playbook details
│   └── POST /{id}/execute  # Execute playbook
├── contracts/               # Smart contract analysis
│   ├── POST /scan          # Scan contract
│   ├── GET /{address}      # Get contract details
│   └── GET /{address}/monitor # Monitor contract
└── intel/                   # Intelligence hub
    ├── GET /search          # Search intelligence
    ├── POST /ioc           # Submit IOC
    └── GET /feeds          # Get intelligence feeds
```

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

### Security Guidelines
- Validate all input data
- Implement proper authentication
- Use HTTPS in production
- Implement rate limiting
- Sanitize all database queries
- Use environment variables for secrets

### API Guidelines
- Follow RESTful principles
- Use proper HTTP status codes
- Implement comprehensive error responses
- Add request/response validation
- Use pagination for large datasets
- Implement proper caching

## AI Integration

### LangGraph Workflows
```python
# TODO: Implement threat detection workflow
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
# TODO: Implement specialized agents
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
# TODO: Implement retrieval tools
class ThreatIntelligenceTool(BaseTool):
    """Tool for querying threat intelligence"""
    pass

class BlockchainAnalysisTool(BaseTool):
    """Tool for blockchain transaction analysis"""
    pass
```

## Testing Strategy

### Unit Tests
- Test all utility functions
- Test database models
- Test API endpoints
- Test authentication logic

### Integration Tests
- Test database operations
- Test external API integrations
- Test AI agent workflows
- Test end-to-end scenarios

### Performance Tests
- Test API response times
- Test database query performance
- Test concurrent user load
- Test memory usage

## Deployment

### Environment Setup
- Configure environment variables
- Set up database connections
- Configure Redis cache
- Set up monitoring and logging

### Production Considerations
- Use proper WSGI server (Gunicorn)
- Implement health checks
- Set up load balancing
- Configure SSL/TLS
- Implement backup strategies

## Monitoring and Observability

### Logging
- Use structured logging (JSON)
- Include correlation IDs
- Log all API requests
- Log security events
- Log performance metrics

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
- Overall system health

## Next Steps

1. **Set up database models and migrations**
2. **Implement authentication system**
3. **Create core API endpoints**
4. **Set up data ingestion pipeline**
5. **Integrate AI agents and workflows**
6. **Implement real-time features**
7. **Add smart contract analysis**
8. **Set up monitoring and logging**
9. **Implement comprehensive testing**
10. **Prepare for production deployment**

## Notes for AI Development

When implementing features:
- Always include proper type hints
- Add comprehensive error handling
- Implement proper logging
- Use async/await patterns
- Follow security best practices
- Add proper documentation
- Test thoroughly before committing
- Consider performance implications
