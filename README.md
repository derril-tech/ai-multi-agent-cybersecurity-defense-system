# SentinelMesh AI - Multi-Agent Cybersecurity Defense System

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![Node.js 18+](https://img.shields.io/badge/node-18+-green.svg)](https://nodejs.org/)

> **Detect, explain, and respond — across cloud, endpoints, and chains.**

SentinelMesh AI is a comprehensive cybersecurity defense system that unifies Web2 and Web3 security monitoring with AI-powered threat detection and response. Built with modern technologies and AI agents, it provides real-time protection across cloud environments, endpoints, and blockchain networks.

## 🚀 Features

### 🔍 **Telemetry Fusion**
- Ingest SIEM, EDR, NDR, cloud logs, identity, and on-chain mempool streams
- Real-time data normalization and correlation
- Multi-source threat intelligence integration

### 🛡️ **On-Chain Defense**
- Monitor wallets, contracts, bridges, and DEX pairs
- Detect flash-loans, rug-pulls, and price manipulation patterns
- Smart contract vulnerability analysis with SWC mapping

### 🤖 **AI-Powered Analysis**
- Multi-agent collaboration using CrewAI and LangGraph
- Explainable AI with confidence scoring and rationale
- Automated threat triage and correlation

### ⚡ **Response Orchestration**
- Guard-railed playbooks for automated response
- Approval gates for safety and compliance
- Integration with external security tools

### 📊 **Governance & Explainability**
- Comprehensive audit trails and compliance reporting
- All findings include evidence, detection logic, and citations
- Role-based access control and approval workflows

## 🏗️ Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Frontend      │    │    Backend      │    │   AI Agents     │
│   (Next.js 14)  │◄──►│   (FastAPI)     │◄──►│  (CrewAI)       │
│                 │    │                 │    │                 │
│ • Dashboard     │    │ • REST API      │    │ • Threat Triage │
│ • Real-time UI  │    │ • WebSockets    │    │ • Incident Cmdr │
│ • Dark Mode     │    │ • Auth/RBAC     │    │ • Contract Audit│
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         │                       │                       │
         ▼                       ▼                       ▼
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   PostgreSQL    │    │     Redis       │    │   Vector DB     │
│   + pgvector    │    │   (Cache/Queue) │    │  (Similarity)   │
│                 │    │                 │    │                 │
│ • User Data     │    │ • Session Mgmt  │    │ • Threat Intel  │
│ • Alerts/Inc    │    │ • Job Queues    │    │ • RAG Search    │
│ • Audit Logs    │    │ • Real-time     │    │ • AI Context    │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

## 🛠️ Tech Stack

### Frontend
- **Framework**: Next.js 14 with App Router
- **Language**: TypeScript
- **Styling**: Tailwind CSS with custom cybersecurity theme
- **State Management**: Zustand + React Query
- **Real-time**: WebSocket integration
- **Charts**: Recharts for data visualization

### Backend
- **Framework**: FastAPI with async support
- **Language**: Python 3.11+
- **Database**: PostgreSQL with pgvector extension
- **Cache**: Redis for caching and job queues
- **Authentication**: JWT with role-based access control
- **AI/ML**: LangGraph, CrewAI, LangChain

### Infrastructure
- **Containerization**: Docker
- **Orchestration**: Kubernetes
- **IaC**: Terraform
- **Monitoring**: OpenTelemetry, Prometheus
- **Logging**: Structured JSON logging

## 📦 Quick Start

### Prerequisites

- **Node.js** 18+ and **npm**
- **Python** 3.11+ and **pip**
- **PostgreSQL** 14+ with pgvector extension
- **Redis** 6+
- **Git**

### 1. Clone the Repository

```bash
git clone https://github.com/your-org/sentinelmesh-ai.git
cd sentinelmesh-ai
```

### 2. Run Development Environment

```bash
# Make the development script executable
chmod +x scripts/dev.sh

# Start the development environment
./scripts/dev.sh
```

This script will:
- Check system requirements
- Install dependencies for both frontend and backend
- Set up environment files
- Start both servers in development mode

### 3. Access the Application

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs

## 🔧 Manual Setup

### Frontend Setup

```bash
cd apps/web

# Install dependencies
npm install

# Set up environment
cp env.example .env.local
# Edit .env.local with your configuration

# Start development server
npm run dev
```

### Backend Setup

```bash
cd apps/api

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up environment
cp env.example .env
# Edit .env with your configuration

# Start development server
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

## 📚 Documentation

- **[API Specification](docs/API_SPEC.md)** - Complete API documentation
- **[Repository Map](docs/REPO_MAP.md)** - Project structure overview
- **[Frontend Guide](README_FRONTEND.md)** - Frontend development guide
- **[Backend Guide](README_BACKEND.md)** - Backend development guide

## 🏛️ Project Structure

```
sentinelmesh-ai/
├── apps/                          # Main applications
│   ├── web/                       # Next.js frontend
│   │   ├── app/                   # App Router pages
│   │   ├── components/            # React components
│   │   ├── lib/                   # Utilities
│   │   └── types/                 # TypeScript types
│   └── api/                       # FastAPI backend
│       ├── app/                   # Application code
│       │   ├── api/               # API endpoints
│       │   ├── core/              # Core modules
│       │   ├── models/            # Database models
│       │   └── services/          # Business logic
│       └── requirements.txt       # Python dependencies
├── packages/                      # Shared packages
│   ├── ui/                        # UI component library
│   ├── workflows/                 # LangGraph workflows
│   └── agents/                    # CrewAI agents
├── docs/                          # Documentation
├── scripts/                       # Development scripts
└── README.md                      # This file
```

## 🔐 Security Features

- **Authentication**: JWT with MFA support
- **Authorization**: Role-based access control (RBAC)
- **Audit Logging**: Comprehensive audit trails
- **Data Encryption**: At-rest and in-transit encryption
- **Input Validation**: Comprehensive input sanitization
- **Rate Limiting**: API protection against abuse

## 🤖 AI Integration

### LangGraph Workflows
- Deterministic workflow orchestration
- State machine-based threat detection
- Automated response coordination

### CrewAI Agents
- **Threat Triage Agent**: Analyzes and prioritizes alerts
- **Incident Commander**: Coordinates incident response
- **Contract Auditor**: Analyzes smart contract security

### LangChain Tools
- Threat intelligence retrieval
- Blockchain transaction analysis
- Vulnerability assessment tools

## 🧪 Testing

### Frontend Testing
```bash
cd apps/web
npm run test          # Unit tests
npm run test:e2e      # End-to-end tests
```

### Backend Testing
```bash
cd apps/api
source venv/bin/activate
pytest                # Unit tests
pytest --cov=app      # With coverage
```

## 🚀 Deployment

### Docker Deployment
```bash
# Build and run with Docker Compose
docker-compose up -d
```

### Kubernetes Deployment
```bash
# Deploy to Kubernetes
kubectl apply -f infra/kubernetes/
```

## 📈 Performance Targets

- **API Response Time**: <500ms for 95th percentile
- **Database Queries**: <100ms for complex queries
- **Concurrent Users**: 10,000+ simultaneous users
- **Uptime**: 99.9% availability
- **Lighthouse Score**: ≥95 for all metrics

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Guidelines

- Follow the coding standards in each application
- Add tests for new features
- Update documentation
- Ensure security compliance
- Test thoroughly before committing

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

- **Documentation**: Check the [docs/](docs/) directory
- **Issues**: Report bugs and feature requests via GitHub Issues
- **Discussions**: Join the community discussions
- **Security**: Report security issues to security@sentinelmesh.ai

## 🙏 Acknowledgments

- Built with modern AI/ML technologies
- Inspired by cybersecurity best practices
- Community-driven development
- Open source contributions welcome

---

**SentinelMesh AI** - Protecting digital assets with intelligent defense systems.