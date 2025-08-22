// API client for SentinelMesh AI frontend

import axios, { AxiosInstance, AxiosResponse, AxiosError } from 'axios';
import { 
  ApiResponse, 
  ApiError, 
  PaginatedResponse,
  Alert,
  Incident,
  Playbook,
  Contract,
  IntelligenceResult,
  LoginCredentials,
  AuthResponse,
  User,
  AlertFilters,
  IncidentFilters,
  CreateIncidentData,
  UpdateAlertData,
  ExecutePlaybookData
} from '@/types';

class ApiClient {
  private client: AxiosInstance;
  private baseURL: string;

  constructor() {
    this.baseURL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
    
    this.client = axios.create({
      baseURL: `${this.baseURL}/api/v1`,
      headers: {
        'Content-Type': 'application/json',
      },
      timeout: 30000,
    });

    // Request interceptor for authentication
    this.client.interceptors.request.use(
      (config) => {
        const token = this.getToken();
        if (token) {
          config.headers.Authorization = `Bearer ${token}`;
        }
        return config;
      },
      (error) => {
        return Promise.reject(error);
      }
    );

    // Response interceptor for error handling
    this.client.interceptors.response.use(
      (response: AxiosResponse) => {
        return response;
      },
      (error: AxiosError) => {
        if (error.response?.status === 401) {
          // Handle token expiration
          this.handleTokenExpiration();
        }
        return Promise.reject(error);
      }
    );
  }

  // Token management
  private getToken(): string | null {
    if (typeof window !== 'undefined') {
      return localStorage.getItem('access_token');
    }
    return null;
  }

  private setToken(token: string): void {
    if (typeof window !== 'undefined') {
      localStorage.setItem('access_token', token);
    }
  }

  private removeToken(): void {
    if (typeof window !== 'undefined') {
      localStorage.removeItem('access_token');
      localStorage.removeItem('refresh_token');
    }
  }

  private handleTokenExpiration(): void {
    this.removeToken();
    // Redirect to login page
    if (typeof window !== 'undefined') {
      window.location.href = '/login';
    }
  }

  // Authentication endpoints
  async login(credentials: LoginCredentials): Promise<AuthResponse> {
    const response = await this.client.post<ApiResponse<AuthResponse>>('/auth/login', credentials);
    const { data } = response.data;
    
    this.setToken(data.access_token);
    if (typeof window !== 'undefined') {
      localStorage.setItem('refresh_token', data.refresh_token);
    }
    
    return data;
  }

  async logout(): Promise<void> {
    try {
      await this.client.post('/auth/logout');
    } catch (error) {
      // Continue with logout even if API call fails
    } finally {
      this.removeToken();
    }
  }

  async refreshToken(): Promise<AuthResponse> {
    const refreshToken = localStorage.getItem('refresh_token');
    if (!refreshToken) {
      throw new Error('No refresh token available');
    }

    const response = await this.client.post<ApiResponse<AuthResponse>>('/auth/refresh', {
      refresh_token: refreshToken
    });
    
    const { data } = response.data;
    this.setToken(data.access_token);
    localStorage.setItem('refresh_token', data.refresh_token);
    
    return data;
  }

  async getCurrentUser(): Promise<User> {
    const response = await this.client.get<ApiResponse<User>>('/auth/me');
    return response.data.data;
  }

  // Alert endpoints
  async getAlerts(filters?: AlertFilters, page: number = 1, limit: number = 20): Promise<PaginatedResponse<Alert>> {
    const params = new URLSearchParams({
      page: page.toString(),
      limit: limit.toString(),
      ...filters
    });

    const response = await this.client.get<ApiResponse<PaginatedResponse<Alert>>>(`/alerts?${params}`);
    return response.data.data;
  }

  async getAlert(id: string): Promise<Alert> {
    const response = await this.client.get<ApiResponse<Alert>>(`/alerts/${id}`);
    return response.data.data;
  }

  async updateAlert(id: string, updates: UpdateAlertData): Promise<void> {
    await this.client.patch(`/alerts/${id}`, updates);
  }

  async correlateAlert(id: string): Promise<any> {
    const response = await this.client.post<ApiResponse<any>>(`/alerts/${id}/correlate`);
    return response.data.data;
  }

  async enrichAlert(id: string): Promise<any> {
    const response = await this.client.post<ApiResponse<any>>(`/alerts/${id}/enrich`);
    return response.data.data;
  }

  // Incident endpoints
  async getIncidents(filters?: IncidentFilters, page: number = 1, limit: number = 20): Promise<PaginatedResponse<Incident>> {
    const params = new URLSearchParams({
      page: page.toString(),
      limit: limit.toString(),
      ...filters
    });

    const response = await this.client.get<ApiResponse<PaginatedResponse<Incident>>>(`/incidents?${params}`);
    return response.data.data;
  }

  async getIncident(id: string): Promise<Incident> {
    const response = await this.client.get<ApiResponse<Incident>>(`/incidents/${id}`);
    return response.data.data;
  }

  async createIncident(data: CreateIncidentData): Promise<{ incident_id: string }> {
    const response = await this.client.post<ApiResponse<{ incident_id: string }>>('/incidents', data);
    return response.data.data;
  }

  async updateIncident(id: string, updates: Partial<Incident>): Promise<void> {
    await this.client.patch(`/incidents/${id}`, updates);
  }

  async addTimelineEntry(incidentId: string, entry: any): Promise<void> {
    await this.client.post(`/incidents/${incidentId}/timeline`, entry);
  }

  async executeAction(incidentId: string, action: any): Promise<any> {
    const response = await this.client.post<ApiResponse<any>>(`/incidents/${incidentId}/actions`, action);
    return response.data.data;
  }

  // Playbook endpoints
  async getPlaybooks(): Promise<Playbook[]> {
    const response = await this.client.get<ApiResponse<Playbook[]>>('/playbooks');
    return response.data.data;
  }

  async getPlaybook(id: string): Promise<Playbook> {
    const response = await this.client.get<ApiResponse<Playbook>>(`/playbooks/${id}`);
    return response.data.data;
  }

  async executePlaybook(playbookId: string, data: ExecutePlaybookData): Promise<any> {
    const response = await this.client.post<ApiResponse<any>>(`/playbooks/${playbookId}/execute`, data);
    return response.data.data;
  }

  // Contract endpoints
  async scanContract(data: { contract_address: string; chain_id: number; bytecode?: string; source_code?: string }): Promise<Contract> {
    const response = await this.client.post<ApiResponse<Contract>>('/contracts/scan', data);
    return response.data.data;
  }

  async getContract(address: string, chainId: number = 1): Promise<Contract> {
    const response = await this.client.get<ApiResponse<Contract>>(`/contracts/${address}?chain_id=${chainId}`);
    return response.data.data;
  }

  async getContractMonitoring(address: string, chainId: number = 1): Promise<any> {
    const response = await this.client.get<ApiResponse<any>>(`/contracts/${address}/monitor?chain_id=${chainId}`);
    return response.data.data;
  }

  // Intelligence endpoints
  async searchIntelligence(query: string, type?: string, limit: number = 20): Promise<{ results: IntelligenceResult[]; ai_insights: any }> {
    const params = new URLSearchParams({
      q: query,
      limit: limit.toString(),
      ...(type && { type })
    });

    const response = await this.client.get<ApiResponse<{ results: IntelligenceResult[]; ai_insights: any }>>(`/intel/search?${params}`);
    return response.data.data;
  }

  async submitIOC(data: { type: string; value: string; context: string; confidence: number }): Promise<any> {
    const response = await this.client.post<ApiResponse<any>>('/intel/ioc', data);
    return response.data.data;
  }

  async getIntelligenceFeeds(): Promise<any> {
    const response = await this.client.get<ApiResponse<any>>('/intel/feeds');
    return response.data.data;
  }

  async getIndicators(type?: string, limit: number = 20): Promise<any> {
    const params = new URLSearchParams({
      limit: limit.toString(),
      ...(type && { type })
    });

    const response = await this.client.get<ApiResponse<any>>(`/intel/indicators?${params}`);
    return response.data.data;
  }

  // Health check
  async healthCheck(): Promise<any> {
    const response = await this.client.get('/health');
    return response.data;
  }
}

// Create singleton instance
export const apiClient = new ApiClient();

// Export for use in components
export default apiClient;
