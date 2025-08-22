// WebSocket client for real-time updates in SentinelMesh AI

import { 
  WebSocketMessage, 
  AlertWebSocketMessage, 
  IncidentWebSocketMessage,
  Alert,
  Incident
} from '@/types';

type WebSocketEventHandler = (data: any) => void;
type WebSocketErrorHandler = (error: Event) => void;

class WebSocketClient {
  private ws: WebSocket | null = null;
  private url: string;
  private reconnectAttempts: number = 0;
  private maxReconnectAttempts: number = 5;
  private reconnectDelay: number = 1000;
  private eventHandlers: Map<string, WebSocketEventHandler[]> = new Map();
  private errorHandlers: WebSocketErrorHandler[] = [];
  private isConnecting: boolean = false;
  private isConnected: boolean = false;

  constructor() {
    this.url = process.env.NEXT_PUBLIC_WS_URL || 'ws://localhost:8000';
  }

  // Connection management
  connect(): Promise<void> {
    return new Promise((resolve, reject) => {
      if (this.isConnecting || this.isConnected) {
        resolve();
        return;
      }

      this.isConnecting = true;

      try {
        this.ws = new WebSocket(this.url);

        this.ws.onopen = () => {
          console.log('WebSocket connected');
          this.isConnected = true;
          this.isConnecting = false;
          this.reconnectAttempts = 0;
          resolve();
        };

        this.ws.onmessage = (event) => {
          try {
            const message: WebSocketMessage = JSON.parse(event.data);
            this.handleMessage(message);
          } catch (error) {
            console.error('Failed to parse WebSocket message:', error);
          }
        };

        this.ws.onclose = (event) => {
          console.log('WebSocket disconnected:', event.code, event.reason);
          this.isConnected = false;
          this.isConnecting = false;
          
          if (!event.wasClean && this.reconnectAttempts < this.maxReconnectAttempts) {
            this.scheduleReconnect();
          }
        };

        this.ws.onerror = (error) => {
          console.error('WebSocket error:', error);
          this.isConnecting = false;
          this.handleError(error);
          reject(error);
        };

      } catch (error) {
        this.isConnecting = false;
        reject(error);
      }
    });
  }

  disconnect(): void {
    if (this.ws) {
      this.ws.close(1000, 'Client disconnect');
      this.ws = null;
    }
    this.isConnected = false;
    this.isConnecting = false;
  }

  private scheduleReconnect(): void {
    this.reconnectAttempts++;
    const delay = this.reconnectDelay * Math.pow(2, this.reconnectAttempts - 1);
    
    console.log(`Scheduling WebSocket reconnect in ${delay}ms (attempt ${this.reconnectAttempts})`);
    
    setTimeout(() => {
      if (!this.isConnected && !this.isConnecting) {
        this.connect().catch(console.error);
      }
    }, delay);
  }

  // Message handling
  private handleMessage(message: WebSocketMessage): void {
    const handlers = this.eventHandlers.get(message.type);
    if (handlers) {
      handlers.forEach(handler => {
        try {
          handler(message.data);
        } catch (error) {
          console.error('Error in WebSocket event handler:', error);
        }
      });
    }
  }

  private handleError(error: Event): void {
    this.errorHandlers.forEach(handler => {
      try {
        handler(error);
      } catch (err) {
        console.error('Error in WebSocket error handler:', err);
      }
    });
  }

  // Event subscription
  on(event: string, handler: WebSocketEventHandler): void {
    if (!this.eventHandlers.has(event)) {
      this.eventHandlers.set(event, []);
    }
    this.eventHandlers.get(event)!.push(handler);
  }

  off(event: string, handler: WebSocketEventHandler): void {
    const handlers = this.eventHandlers.get(event);
    if (handlers) {
      const index = handlers.indexOf(handler);
      if (index > -1) {
        handlers.splice(index, 1);
      }
    }
  }

  onError(handler: WebSocketErrorHandler): void {
    this.errorHandlers.push(handler);
  }

  // Channel subscription
  subscribe(channel: string): void {
    if (this.isConnected && this.ws) {
      this.send({
        type: 'subscribe',
        channel: channel
      });
    }
  }

  unsubscribe(channel: string): void {
    if (this.isConnected && this.ws) {
      this.send({
        type: 'unsubscribe',
        channel: channel
      });
    }
  }

  // Message sending
  send(message: any): void {
    if (this.isConnected && this.ws && this.ws.readyState === WebSocket.OPEN) {
      this.ws.send(JSON.stringify(message));
    } else {
      console.warn('WebSocket not connected, cannot send message');
    }
  }

  // Connection status
  get connected(): boolean {
    return this.isConnected;
  }

  get connecting(): boolean {
    return this.isConnecting;
  }

  // Specific event handlers for SentinelMesh
  onAlert(handler: (alert: Alert) => void): void {
    this.on('alert', handler);
  }

  onIncidentUpdate(handler: (update: { incident_id: string; update: Partial<Incident> }) => void): void {
    this.on('incident_update', handler);
  }

  onContractAlert(handler: (alert: any) => void): void {
    this.on('contract_alert', handler);
  }

  onPlaybookExecution(handler: (execution: any) => void): void {
    this.on('playbook_execution', handler);
  }

  onSystemStatus(handler: (status: any) => void): void {
    this.on('system_status', handler);
  }

  // Subscribe to specific channels
  subscribeToAlerts(): void {
    this.subscribe('alerts');
  }

  subscribeToIncident(incidentId: string): void {
    this.subscribe(`incident:${incidentId}`);
  }

  subscribeToContract(address: string, chainId: number): void {
    this.subscribe(`contract:${chainId}:${address}`);
  }

  subscribeToSystemStatus(): void {
    this.subscribe('system_status');
  }
}

// Create singleton instance
export const wsClient = new WebSocketClient();

// Export for use in components
export default wsClient;
