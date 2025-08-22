# SentinelMesh AI Frontend

## Overview
The frontend application for the SentinelMesh AI Multi-Agent Cybersecurity Defense System, built with Next.js 14, TypeScript, and Tailwind CSS.

## Features
- **Modern UI**: Built with Next.js 14 App Router and React 18
- **Type Safety**: Full TypeScript implementation
- **Responsive Design**: Mobile-first approach with Tailwind CSS
- **Real-time Updates**: WebSocket integration for live data
- **Dark Mode**: Built-in dark/light theme support
- **Accessibility**: WCAG 2.1 AA compliant
- **Security**: JWT authentication with role-based access control

## Tech Stack
- **Framework**: Next.js 14 with App Router
- **Language**: TypeScript
- **Styling**: Tailwind CSS with custom cybersecurity theme
- **State Management**: Zustand
- **Data Fetching**: React Query
- **Real-time**: Socket.io Client
- **Charts**: Recharts
- **Icons**: Lucide React
- **Forms**: React Hook Form
- **Notifications**: React Hot Toast

## Prerequisites
- Node.js 18+ 
- npm or yarn
- Backend API running (see backend README)

## Quick Start

### 1. Install Dependencies
```bash
cd apps/web
npm install
```

### 2. Environment Setup
```bash
# Copy environment template
cp env.example .env.local

# Edit .env.local with your configuration
# See env.example for required variables
```

### 3. Start Development Server
```bash
npm run dev
```

The application will be available at `http://localhost:3000`

## Available Scripts

### Development
```bash
npm run dev          # Start development server
npm run build        # Build for production
npm run start        # Start production server
npm run lint         # Run ESLint
npm run type-check   # Run TypeScript type checking
```

### Testing
```bash
npm run test         # Run unit tests
npm run test:watch   # Run tests in watch mode
npm run test:e2e     # Run end-to-end tests
```

## Project Structure

```
apps/web/
├── app/                    # Next.js App Router pages
│   ├── (auth)/            # Authentication pages
│   ├── dashboard/         # Main dashboard
│   ├── alerts/            # Alert management
│   ├── incidents/         # Incident response
│   ├── contracts/         # Smart contract analysis
│   ├── playbooks/         # Response playbooks
│   ├── intel/             # Intelligence hub
│   ├── globals.css        # Global styles
│   ├── layout.tsx         # Root layout
│   └── page.tsx           # Home page
├── components/            # Reusable components
│   ├── ui/                # Base UI components
│   ├── layout/            # Layout components
│   ├── forms/             # Form components
│   ├── charts/            # Data visualization
│   └── features/          # Feature-specific components
├── lib/                   # Utility libraries
├── hooks/                 # Custom React hooks
├── types/                 # TypeScript type definitions
├── styles/                # Additional styles
├── public/                # Static assets
└── package.json           # Dependencies and scripts
```

## Key Components

### Authentication
- JWT-based authentication
- Role-based access control (RBAC)
- Multi-factor authentication (MFA)
- Session management

### Dashboard
- Real-time alert stream
- Incident overview
- Performance metrics
- Quick actions

### Alert Management
- Alert filtering and search
- Alert details with evidence
- Status updates
- Correlation view

### Incident Response
- Incident creation and management
- Timeline tracking
- Playbook execution
- Action approval workflow

### Smart Contract Analysis
- Contract upload and scanning
- SWC vulnerability display
- Security score visualization
- Risk assessment reports

### Intelligence Hub
- RAG-powered search
- IOC management
- Threat intelligence feeds
- TTP mapping

## Styling Guidelines

### Color Palette
The application uses a custom cybersecurity theme with:

- **Primary**: Blue shades for main actions
- **Security Status**: 
  - Critical: Red (#dc2626)
  - High: Orange (#ea580c)
  - Medium: Amber (#d97706)
  - Low: Green (#059669)
  - Info: Blue (#2563eb)
- **Dark Theme**: Custom dark palette for better UX

### Component Styling
- Use Tailwind CSS utility classes
- Follow the component library patterns
- Ensure responsive design
- Maintain accessibility standards

## State Management

### Global State (Zustand)
```typescript
// Authentication state
interface AuthState {
  user: User | null;
  token: string | null;
  isAuthenticated: boolean;
  login: (credentials: LoginCredentials) => Promise<void>;
  logout: () => void;
}

// Alert state
interface AlertState {
  alerts: Alert[];
  loading: boolean;
  fetchAlerts: () => Promise<void>;
  updateAlert: (id: string, updates: Partial<Alert>) => Promise<void>;
}
```

### Server State (React Query)
```typescript
// API data fetching
const { data: alerts, isLoading, error } = useQuery({
  queryKey: ['alerts'],
  queryFn: () => api.getAlerts(),
  refetchInterval: 30000, // Refetch every 30 seconds
});
```

## API Integration

### API Client
```typescript
// Base API client with authentication
const apiClient = axios.create({
  baseURL: process.env.NEXT_PUBLIC_API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor for authentication
apiClient.interceptors.request.use((config) => {
  const token = getToken();
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});
```

### WebSocket Integration
```typescript
// Real-time updates
const socket = io(process.env.NEXT_PUBLIC_WS_URL);

socket.on('alert', (alert: Alert) => {
  // Update alert state
  alertStore.addAlert(alert);
});

socket.on('incident_update', (update: IncidentUpdate) => {
  // Update incident state
  incidentStore.updateIncident(update);
});
```

## Testing

### Unit Tests
- Component rendering tests
- Hook testing
- Utility function tests
- State management tests

### Integration Tests
- API integration tests
- Authentication flow tests
- Real-time update tests

### E2E Tests
- User workflow tests
- Critical path testing
- Cross-browser testing

## Performance Optimization

### Bundle Optimization
- Code splitting with dynamic imports
- Image optimization
- Tree shaking
- Bundle analysis

### Runtime Performance
- Virtual scrolling for large lists
- Memoization for expensive components
- Optimized re-renders
- Efficient data fetching

## Deployment

### Vercel Deployment
1. Connect repository to Vercel
2. Configure environment variables
3. Set up custom domain (optional)
4. Configure build settings

### Environment Variables
```bash
# Required
NEXT_PUBLIC_API_URL=https://api.sentinelmesh.ai
NEXT_PUBLIC_WS_URL=wss://api.sentinelmesh.ai

# Optional
NEXT_PUBLIC_ANALYTICS_ID=your-analytics-id
NEXT_PUBLIC_SENTRY_DSN=your-sentry-dsn
```

## Troubleshooting

### Common Issues

1. **Build Errors**
   - Check TypeScript types
   - Verify all dependencies are installed
   - Clear Next.js cache: `rm -rf .next`

2. **API Connection Issues**
   - Verify backend is running
   - Check environment variables
   - Test API endpoints directly

3. **Styling Issues**
   - Clear browser cache
   - Check Tailwind CSS configuration
   - Verify custom CSS is loaded

## Contributing

1. Follow the coding standards
2. Add tests for new features
3. Update documentation
4. Ensure accessibility compliance
5. Test across different browsers

## Support

For issues and questions:
- Check the troubleshooting section
- Review the API documentation
- Consult the backend team for API issues
- Check the project documentation
