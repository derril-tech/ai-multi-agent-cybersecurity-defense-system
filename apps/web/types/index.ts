// Core application types for SentinelMesh AI

// User and Authentication
export interface User {
  id: string;
  email: string;
  name: string;
  role: UserRole;
  permissions: string[];
  organization?: string;
  mfa_enabled: boolean;
  last_login: string;
  created_at: string;
}

export type UserRole = 'analyst' | 'manager' | 'admin';

// Authentication
export interface LoginCredentials {
  email: string;
  password: string;
  mfa_code?: string;
}

export interface AuthResponse {
  access_token: string;
  refresh_token: string;
  token_type: string;
  expires_in: number;
  user: User;
}

// Alerts
export interface Alert {
  id: string;
  title: string;
  description: string;
  severity: AlertSeverity;
  status: AlertStatus;
  source: AlertSource;
  created_at: string;
  updated_at: string;
  evidence: Record<string, any>;
  att_ck_mapping: string[];
  confidence_score: number;
  ai_analysis?: AIAnalysis;
  related_alerts?: string[];
}

export type AlertSeverity = 'critical' | 'high' | 'medium' | 'low' | 'info';
export type AlertStatus = 'open' | 'investigating' | 'resolved' | 'false_positive';
export type AlertSource = 'siem' | 'edr' | 'blockchain' | 'cloud' | 'manual';

// Incidents
export interface Incident {
  id: string;
  title: string;
  description: string;
  priority: IncidentPriority;
  status: IncidentStatus;
  created_at: string;
  updated_at: string;
  assignee: User;
  alerts: string[];
  timeline: TimelineEvent[];
  playbooks: string[];
  actions_taken: Action[];
}

export type IncidentPriority = 'critical' | 'high' | 'medium' | 'low';
export type IncidentStatus = 'open' | 'investigating' | 'contained' | 'resolved';

export interface TimelineEvent {
  id: string;
  timestamp: string;
  action: string;
  actor: string;
  details: string;
}

export interface Action {
  id: string;
  type: string;
  status: ActionStatus;
  timestamp: string;
  approved_by?: string;
  parameters?: Record<string, any>;
}

export type ActionStatus = 'pending' | 'approved' | 'executing' | 'completed' | 'failed';

// Playbooks
export interface Playbook {
  id: string;
  name: string;
  description: string;
  category: string;
  steps: PlaybookStep[];
  estimated_total_time: string;
  created_at: string;
  updated_at: string;
}

export interface PlaybookStep {
  id: string;
  name: string;
  description: string;
  action_type: string;
  approval_required: boolean;
  estimated_time: string;
  parameters?: Record<string, any>;
}

// Smart Contracts
export interface Contract {
  id: string;
  address: string;
  chain_id: number;
  name?: string;
  symbol?: string;
  bytecode?: string;
  abi?: any[];
  scan_results: ContractScanResults;
  monitoring: ContractMonitoring;
  created_at: string;
  updated_at: string;
}

export interface ContractScanResults {
  swc_findings: SWCFinding[];
  security_score: number;
  risk_level: string;
  recommendations: string[];
  last_scan: string;
}

export interface SWCFinding {
  swc_id: string;
  title: string;
  severity: string;
  description: string;
  line_numbers: number[];
  recommendation: string;
}

export interface ContractMonitoring {
  enabled: boolean;
  alerts: string[];
  risk_score: number;
  last_activity: string;
}

// Intelligence
export interface IntelligenceResult {
  id: string;
  title: string;
  content: string;
  type: IntelligenceType;
  confidence: number;
  sources: string[];
  related_ttps: string[];
  last_updated: string;
}

export type IntelligenceType = 'ioc' | 'ttp' | 'threat_actor' | 'tool' | 'malware';

export interface IOC {
  id: string;
  type: string;
  value: string;
  context: string;
  confidence: number;
  first_seen: string;
  last_seen: string;
  sources: string[];
  threat_score: number;
}

// AI Analysis
export interface AIAnalysis {
  threat_type: string;
  confidence: number;
  explanation: string;
  recommended_actions: string[];
  related_indicators?: string[];
}

// API Responses
export interface PaginatedResponse<T> {
  data: T[];
  pagination: {
    page: number;
    limit: number;
    total: number;
    pages: number;
  };
}

export interface ApiResponse<T> {
  success: boolean;
  data: T;
  message?: string;
  timestamp: string;
}

export interface ApiError {
  success: false;
  error: {
    code: string;
    message: string;
    details?: any;
  };
  timestamp: string;
}

// WebSocket Messages
export interface WebSocketMessage {
  type: string;
  data: any;
  timestamp: string;
}

export interface AlertWebSocketMessage extends WebSocketMessage {
  type: 'alert';
  data: Alert;
}

export interface IncidentWebSocketMessage extends WebSocketMessage {
  type: 'incident_update';
  data: {
    incident_id: string;
    update: Partial<Incident>;
  };
}

// Dashboard
export interface DashboardStats {
  active_alerts: number;
  security_score: number;
  incidents: number;
  mttr: string;
  alerts_trend: number;
  score_trend: number;
}

// Filters and Search
export interface AlertFilters {
  severity?: AlertSeverity[];
  status?: AlertStatus[];
  source?: AlertSource[];
  start_date?: string;
  end_date?: string;
  search?: string;
}

export interface IncidentFilters {
  priority?: IncidentPriority[];
  status?: IncidentStatus[];
  assignee?: string;
  start_date?: string;
  end_date?: string;
  search?: string;
}

// Form Data
export interface CreateIncidentData {
  title: string;
  description: string;
  priority: IncidentPriority;
  alert_ids: string[];
  assignee?: string;
}

export interface UpdateAlertData {
  status?: AlertStatus;
  notes?: string;
  assigned_to?: string;
}

export interface ExecutePlaybookData {
  incident_id: string;
  parameters: Record<string, any>;
}

// Blockchain
export interface BlockchainTransaction {
  hash: string;
  from: string;
  to: string;
  value: string;
  gas_used: string;
  gas_price: string;
  block_number: number;
  timestamp: string;
  status: 'pending' | 'confirmed' | 'failed';
}

export interface BlockchainAddress {
  address: string;
  chain_id: number;
  tags: string[];
  risk_score: number;
  balance: string;
  transaction_count: number;
  last_activity: string;
}

// Utility Types
export type LoadingState = 'idle' | 'loading' | 'success' | 'error';

export interface LoadingStateData<T> {
  data: T | null;
  loading: LoadingState;
  error: string | null;
}

// Theme
export type Theme = 'light' | 'dark';

// Notifications
export interface Notification {
  id: string;
  type: 'info' | 'success' | 'warning' | 'error';
  title: string;
  message: string;
  timestamp: string;
  read: boolean;
  action?: {
    label: string;
    url: string;
  };
}
