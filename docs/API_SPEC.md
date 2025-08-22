# API Specification - SentinelMesh AI

## Overview
This document defines the REST API specification for the SentinelMesh AI Multi-Agent Cybersecurity Defense System. The API follows RESTful principles and uses JSON for data exchange.

## Base URL
- **Development**: `http://localhost:8000/api/v1`
- **Production**: `https://api.sentinelmesh.ai/api/v1`

## Authentication
All API endpoints require authentication using JWT tokens, except for `/auth/login` and `/auth/register`.

### Authentication Flow
1. **Login**: `POST /auth/login` with credentials
2. **Receive**: JWT token in response
3. **Include**: Token in `Authorization: Bearer <token>` header
4. **Refresh**: Use `/auth/refresh` to get new token

## Common Response Format
```json
{
  "success": true,
  "data": {},
  "message": "Operation completed successfully",
  "timestamp": "2024-01-01T00:00:00Z"
}
```

## Error Response Format
```json
{
  "success": false,
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Invalid input data",
    "details": {
      "field": "email",
      "issue": "Invalid email format"
    }
  },
  "timestamp": "2024-01-01T00:00:00Z"
}
```

## API Endpoints

### Authentication (`/auth`)

#### POST /auth/login
Authenticate user and receive JWT token.

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "securepassword",
  "mfa_code": "123456"  // Optional
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "access_token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
    "refresh_token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
    "token_type": "bearer",
    "expires_in": 1800,
    "user": {
      "id": "user_123",
      "email": "user@example.com",
      "role": "analyst",
      "permissions": ["read:alerts", "write:incidents"]
    }
  }
}
```

#### POST /auth/refresh
Refresh JWT token using refresh token.

**Request Body:**
```json
{
  "refresh_token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
```

#### POST /auth/logout
Invalidate current session.

### Alerts (`/alerts`)

#### GET /alerts
Retrieve paginated list of alerts with filtering.

**Query Parameters:**
- `page`: Page number (default: 1)
- `limit`: Items per page (default: 20, max: 100)
- `severity`: Filter by severity (critical, high, medium, low)
- `status`: Filter by status (open, investigating, resolved)
- `source`: Filter by source (siem, edr, blockchain, cloud)
- `start_date`: Start date filter (ISO 8601)
- `end_date`: End date filter (ISO 8601)

**Response:**
```json
{
  "success": true,
  "data": {
    "alerts": [
      {
        "id": "alert_123",
        "title": "Suspicious Login Attempt",
        "description": "Multiple failed login attempts detected",
        "severity": "high",
        "status": "open",
        "source": "siem",
        "created_at": "2024-01-01T00:00:00Z",
        "updated_at": "2024-01-01T00:00:00Z",
        "evidence": {
          "ip_address": "192.168.1.100",
          "user_agent": "Mozilla/5.0...",
          "location": "New York, US"
        },
        "att_ck_mapping": ["T1078", "T1110"],
        "confidence_score": 0.85
      }
    ],
    "pagination": {
      "page": 1,
      "limit": 20,
      "total": 150,
      "pages": 8
    }
  }
}
```

#### GET /alerts/{alert_id}
Retrieve specific alert details.

**Response:**
```json
{
  "success": true,
  "data": {
    "id": "alert_123",
    "title": "Suspicious Login Attempt",
    "description": "Multiple failed login attempts detected",
    "severity": "high",
    "status": "open",
    "source": "siem",
    "created_at": "2024-01-01T00:00:00Z",
    "updated_at": "2024-01-01T00:00:00Z",
    "evidence": {
      "ip_address": "192.168.1.100",
      "user_agent": "Mozilla/5.0...",
      "location": "New York, US",
      "raw_logs": "..."
    },
    "att_ck_mapping": ["T1078", "T1110"],
    "confidence_score": 0.85,
    "related_alerts": ["alert_124", "alert_125"],
    "ai_analysis": {
      "threat_type": "credential_access",
      "confidence": 0.85,
      "explanation": "Pattern matches known credential stuffing attacks",
      "recommended_actions": ["block_ip", "reset_password"]
    }
  }
}
```

#### PATCH /alerts/{alert_id}
Update alert status and add notes.

**Request Body:**
```json
{
  "status": "investigating",
  "notes": "Investigating with security team",
  "assigned_to": "analyst_123"
}
```

### Incidents (`/incidents`)

#### GET /incidents
Retrieve paginated list of incidents.

**Query Parameters:**
- `page`: Page number (default: 1)
- `limit`: Items per page (default: 20, max: 100)
- `priority`: Filter by priority (critical, high, medium, low)
- `status`: Filter by status (open, investigating, contained, resolved)
- `start_date`: Start date filter (ISO 8601)
- `end_date`: End date filter (ISO 8601)

#### POST /incidents
Create new incident from alerts.

**Request Body:**
```json
{
  "title": "Data Breach Investigation",
  "description": "Potential data breach detected",
  "priority": "high",
  "alert_ids": ["alert_123", "alert_124"],
  "assignee": "analyst_123"
}
```

#### GET /incidents/{incident_id}
Retrieve incident details with timeline.

**Response:**
```json
{
  "success": true,
  "data": {
    "id": "incident_123",
    "title": "Data Breach Investigation",
    "description": "Potential data breach detected",
    "priority": "high",
    "status": "investigating",
    "created_at": "2024-01-01T00:00:00Z",
    "updated_at": "2024-01-01T00:00:00Z",
    "assignee": {
      "id": "analyst_123",
      "name": "John Doe",
      "email": "john@example.com"
    },
    "alerts": ["alert_123", "alert_124"],
    "timeline": [
      {
        "timestamp": "2024-01-01T00:00:00Z",
        "action": "incident_created",
        "actor": "system",
        "details": "Incident created from alerts"
      },
      {
        "timestamp": "2024-01-01T01:00:00Z",
        "action": "status_changed",
        "actor": "analyst_123",
        "details": "Status changed to investigating"
      }
    ],
    "playbooks": ["playbook_123"],
    "actions_taken": [
      {
        "id": "action_123",
        "type": "block_ip",
        "status": "completed",
        "timestamp": "2024-01-01T01:30:00Z",
        "approved_by": "analyst_123"
      }
    ]
  }
}
```

### Playbooks (`/playbooks`)

#### GET /playbooks
Retrieve available response playbooks.

**Response:**
```json
{
  "success": true,
  "data": {
    "playbooks": [
      {
        "id": "playbook_123",
        "name": "Ransomware Response",
        "description": "Standard response for ransomware incidents",
        "category": "malware",
        "steps": [
          {
            "id": "step_1",
            "name": "Isolate Affected Systems",
            "description": "Disconnect affected systems from network",
            "action_type": "isolate_host",
            "approval_required": true,
            "estimated_time": "5 minutes"
          },
          {
            "id": "step_2",
            "name": "Block Malicious IPs",
            "description": "Block known malicious IP addresses",
            "action_type": "block_ip",
            "approval_required": false,
            "estimated_time": "2 minutes"
          }
        ],
        "estimated_total_time": "30 minutes"
      }
    ]
  }
}
```

#### POST /playbooks/{playbook_id}/execute
Execute playbook for incident.

**Request Body:**
```json
{
  "incident_id": "incident_123",
  "parameters": {
    "target_hosts": ["host_123", "host_124"],
    "block_ips": ["192.168.1.100", "10.0.0.50"]
  }
}
```

### Smart Contracts (`/contracts`)

#### POST /contracts/scan
Analyze smart contract for vulnerabilities.

**Request Body:**
```json
{
  "contract_address": "0x1234567890abcdef...",
  "chain_id": 1,
  "bytecode": "0x608060405234801...",
  "source_code": "// SPDX-License-Identifier: MIT..."
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "contract_address": "0x1234567890abcdef...",
    "chain_id": 1,
    "scan_results": {
      "swc_findings": [
        {
          "swc_id": "SWC-101",
          "title": "Integer Overflow and Underflow",
          "severity": "high",
          "description": "Arithmetic operations can overflow/underflow",
          "line_numbers": [15, 23],
          "recommendation": "Use SafeMath library"
        }
      ],
      "security_score": 65,
      "risk_level": "medium",
      "recommendations": [
        "Implement SafeMath for arithmetic operations",
        "Add access controls for critical functions"
      ]
    },
    "ai_analysis": {
      "threat_assessment": "Medium risk contract with potential vulnerabilities",
      "confidence": 0.78,
      "explanation": "Contract contains common vulnerabilities that could be exploited"
    }
  }
}
```

#### GET /contracts/{contract_address}/monitor
Get monitoring status for contract.

### Intelligence (`/intel`)

#### GET /intel/search
Search intelligence database with RAG.

**Query Parameters:**
- `q`: Search query
- `type`: Content type (ioc, ttp, threat_actor, tool)
- `limit`: Results limit (default: 20, max: 100)

**Response:**
```json
{
  "success": true,
  "data": {
    "query": "APT29",
    "results": [
      {
        "id": "intel_123",
        "title": "APT29 Threat Profile",
        "content": "APT29 is a Russian state-sponsored threat actor...",
        "type": "threat_actor",
        "confidence": 0.92,
        "sources": ["MITRE ATT&CK", "CrowdStrike"],
        "related_ttps": ["T1078", "T1110", "T1059"],
        "last_updated": "2024-01-01T00:00:00Z"
      }
    ],
    "ai_insights": {
      "summary": "APT29 is a sophisticated Russian threat actor",
      "key_indicators": ["specific_ips", "malware_families"],
      "recommended_actions": ["monitor_indicators", "update_detections"]
    }
  }
}
```

#### POST /intel/ioc
Submit new IOC for analysis.

**Request Body:**
```json
{
  "type": "ip_address",
  "value": "192.168.1.100",
  "context": "Detected in suspicious login attempts",
  "confidence": 0.75
}
```

## WebSocket Endpoints

### /ws/alerts
Real-time alert stream.

**Message Format:**
```json
{
  "type": "alert",
  "data": {
    "id": "alert_123",
    "title": "New Alert",
    "severity": "high",
    "timestamp": "2024-01-01T00:00:00Z"
  }
}
```

### /ws/incidents/{incident_id}
Real-time incident updates.

### /ws/sim/{simulation_id}
Real-time simulation progress.

## Rate Limiting
- **Standard**: 100 requests per minute
- **Authenticated**: 1000 requests per hour
- **Admin**: 5000 requests per hour

## Error Codes
- `400`: Bad Request - Invalid input data
- `401`: Unauthorized - Authentication required
- `403`: Forbidden - Insufficient permissions
- `404`: Not Found - Resource not found
- `422`: Validation Error - Invalid request format
- `429`: Too Many Requests - Rate limit exceeded
- `500`: Internal Server Error - Server error
- `503`: Service Unavailable - Service temporarily unavailable

## Data Models

### Alert Model
```typescript
interface Alert {
  id: string;
  title: string;
  description: string;
  severity: 'critical' | 'high' | 'medium' | 'low';
  status: 'open' | 'investigating' | 'resolved';
  source: 'siem' | 'edr' | 'blockchain' | 'cloud';
  created_at: string;
  updated_at: string;
  evidence: Record<string, any>;
  att_ck_mapping: string[];
  confidence_score: number;
  ai_analysis?: {
    threat_type: string;
    confidence: number;
    explanation: string;
    recommended_actions: string[];
  };
}
```

### Incident Model
```typescript
interface Incident {
  id: string;
  title: string;
  description: string;
  priority: 'critical' | 'high' | 'medium' | 'low';
  status: 'open' | 'investigating' | 'contained' | 'resolved';
  created_at: string;
  updated_at: string;
  assignee: User;
  alerts: string[];
  timeline: TimelineEvent[];
  playbooks: string[];
  actions_taken: Action[];
}
```

### User Model
```typescript
interface User {
  id: string;
  email: string;
  name: string;
  role: 'analyst' | 'manager' | 'admin';
  permissions: string[];
  created_at: string;
  last_login: string;
}
```

This API specification provides a comprehensive interface for the SentinelMesh AI platform, enabling secure and efficient interaction with the cybersecurity defense system.
