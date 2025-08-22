'use client';

import { useState, useEffect } from 'react';
import { 
  Activity, 
  Filter, 
  Search, 
  Plus, 
  RefreshCw,
  Download,
  Settings,
  Clock,
  User,
  AlertTriangle,
  CheckCircle,
  XCircle,
  ChevronDown,
  ChevronUp
} from 'lucide-react';
import DashboardLayout from '@/components/layout/DashboardLayout';
import { Incident, IncidentStatus, IncidentSeverity } from '@/types';
import { api } from '@/lib/api';

export default function IncidentsPage() {
  const [incidents, setIncidents] = useState<Incident[]>([]);
  const [filteredIncidents, setFilteredIncidents] = useState<Incident[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [searchTerm, setSearchTerm] = useState('');
  const [filters, setFilters] = useState({
    status: [] as IncidentStatus[],
    severity: [] as IncidentSeverity[],
  });
  const [showFilters, setShowFilters] = useState(false);

  // Load incidents on component mount
  useEffect(() => {
    loadIncidents();
  }, []);

  // Filter incidents when search term or filters change
  useEffect(() => {
    let filtered = incidents;

    // Apply search filter
    if (searchTerm) {
      filtered = filtered.filter(incident =>
        incident.title.toLowerCase().includes(searchTerm.toLowerCase()) ||
        incident.description.toLowerCase().includes(searchTerm.toLowerCase())
      );
    }

    // Apply status filter
    if (filters.status.length > 0) {
      filtered = filtered.filter(incident => filters.status.includes(incident.status));
    }

    // Apply severity filter
    if (filters.severity.length > 0) {
      filtered = filtered.filter(incident => filters.severity.includes(incident.severity));
    }

    setFilteredIncidents(filtered);
  }, [incidents, searchTerm, filters]);

  const loadIncidents = async () => {
    setIsLoading(true);
    try {
      const response = await api.incidents.list({});
      if (response.success) {
        setIncidents(response.data || []);
      }
    } catch (error) {
      console.error('Failed to load incidents:', error);
    } finally {
      setIsLoading(false);
    }
  };

  const handleViewIncident = (incident: Incident) => {
    // TODO: Navigate to incident detail page
    console.log('View incident:', incident.id);
  };

  const handleUpdateStatus = async (incidentId: string, status: IncidentStatus) => {
    try {
      const response = await api.incidents.update(incidentId, { status });
      if (response.success) {
        setIncidents(prev => prev.map(incident => 
          incident.id === incidentId 
            ? { ...incident, status }
            : incident
        ));
      }
    } catch (error) {
      console.error('Failed to update incident status:', error);
    }
  };

  const toggleFilter = (filterType: keyof typeof filters, value: string) => {
    setFilters(prev => ({
      ...prev,
      [filterType]: prev[filterType].includes(value as any)
        ? prev[filterType].filter(v => v !== value)
        : [...prev[filterType], value as any]
    }));
  };

  const clearFilters = () => {
    setFilters({
      status: [],
      severity: [],
    });
    setSearchTerm('');
  };

  const getIncidentStats = () => {
    const total = incidents.length;
    const active = incidents.filter(i => i.status === 'active').length;
    const resolved = incidents.filter(i => i.status === 'resolved').length;
    const critical = incidents.filter(i => i.severity === 'critical').length;
    const high = incidents.filter(i => i.severity === 'high').length;

    return { total, active, resolved, critical, high };
  };

  const formatTime = (dateString: string) => {
    const date = new Date(dateString);
    const now = new Date();
    const diffInMinutes = Math.floor((now.getTime() - date.getTime()) / (1000 * 60));
    
    if (diffInMinutes < 1) return 'Just now';
    if (diffInMinutes < 60) return `${diffInMinutes}m ago`;
    if (diffInMinutes < 1440) return `${Math.floor(diffInMinutes / 60)}h ago`;
    return `${Math.floor(diffInMinutes / 1440)}d ago`;
  };

  const getStatusColor = (status: IncidentStatus) => {
    switch (status) {
      case 'active': return 'text-red-500 bg-red-900/20 border-red-500/50';
      case 'investigating': return 'text-yellow-500 bg-yellow-900/20 border-yellow-500/50';
      case 'contained': return 'text-blue-500 bg-blue-900/20 border-blue-500/50';
      case 'resolved': return 'text-green-500 bg-green-900/20 border-green-500/50';
      default: return 'text-gray-500 bg-gray-900/20 border-gray-500/50';
    }
  };

  const getSeverityColor = (severity: IncidentSeverity) => {
    switch (severity) {
      case 'critical': return 'text-red-500 bg-red-900/20 border-red-500/50';
      case 'high': return 'text-orange-500 bg-orange-900/20 border-orange-500/50';
      case 'medium': return 'text-yellow-500 bg-yellow-900/20 border-yellow-500/50';
      case 'low': return 'text-blue-500 bg-blue-900/20 border-blue-500/50';
      default: return 'text-gray-500 bg-gray-900/20 border-gray-500/50';
    }
  };

  const stats = getIncidentStats();

  return (
    <DashboardLayout>
      <div className="space-y-6">
        {/* Header */}
        <div className="flex items-center justify-between">
          <div>
            <h1 className="text-2xl font-bold text-white">Incidents</h1>
            <p className="text-gray-400 mt-1">
              Manage and track security incidents across your organization
            </p>
          </div>
          <div className="flex items-center space-x-3">
            <button
              onClick={loadIncidents}
              disabled={isLoading}
              className="flex items-center space-x-2 px-3 py-2 bg-gray-700 hover:bg-gray-600 text-white rounded-lg transition-colors disabled:opacity-50"
            >
              <RefreshCw className={`h-4 w-4 ${isLoading ? 'animate-spin' : ''}`} />
              <span>Refresh</span>
            </button>
            <button className="flex items-center space-x-2 px-3 py-2 bg-primary-600 hover:bg-primary-700 text-white rounded-lg transition-colors">
              <Plus className="h-4 w-4" />
              <span>New Incident</span>
            </button>
          </div>
        </div>

        {/* Stats */}
        <div className="grid grid-cols-1 md:grid-cols-5 gap-4">
          <div className="bg-gray-800 rounded-lg p-4">
            <div className="flex items-center">
              <Activity className="h-8 w-8 text-gray-400" />
              <div className="ml-3">
                <p className="text-sm font-medium text-gray-400">Total Incidents</p>
                <p className="text-2xl font-bold text-white">{stats.total}</p>
              </div>
            </div>
          </div>
          <div className="bg-red-900/20 border border-red-500/50 rounded-lg p-4">
            <div className="flex items-center">
              <Activity className="h-8 w-8 text-red-500" />
              <div className="ml-3">
                <p className="text-sm font-medium text-gray-400">Active</p>
                <p className="text-2xl font-bold text-red-500">{stats.active}</p>
              </div>
            </div>
          </div>
          <div className="bg-green-900/20 border border-green-500/50 rounded-lg p-4">
            <div className="flex items-center">
              <CheckCircle className="h-8 w-8 text-green-500" />
              <div className="ml-3">
                <p className="text-sm font-medium text-gray-400">Resolved</p>
                <p className="text-2xl font-bold text-green-500">{stats.resolved}</p>
              </div>
            </div>
          </div>
          <div className="bg-red-900/20 border border-red-500/50 rounded-lg p-4">
            <div className="flex items-center">
              <AlertTriangle className="h-8 w-8 text-red-500" />
              <div className="ml-3">
                <p className="text-sm font-medium text-gray-400">Critical</p>
                <p className="text-2xl font-bold text-red-500">{stats.critical}</p>
              </div>
            </div>
          </div>
          <div className="bg-orange-900/20 border border-orange-500/50 rounded-lg p-4">
            <div className="flex items-center">
              <AlertTriangle className="h-8 w-8 text-orange-500" />
              <div className="ml-3">
                <p className="text-sm font-medium text-gray-400">High</p>
                <p className="text-2xl font-bold text-orange-500">{stats.high}</p>
              </div>
            </div>
          </div>
        </div>

        {/* Search and Filters */}
        <div className="bg-gray-800 rounded-lg p-4">
          <div className="flex flex-col lg:flex-row lg:items-center lg:justify-between space-y-4 lg:space-y-0">
            <div className="flex-1 max-w-lg">
              <div className="relative">
                <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 h-4 w-4 text-gray-400" />
                <input
                  type="text"
                  placeholder="Search incidents..."
                  value={searchTerm}
                  onChange={(e) => setSearchTerm(e.target.value)}
                  className="w-full pl-10 pr-4 py-2 bg-gray-700 border border-gray-600 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent"
                />
              </div>
            </div>
            
            <div className="flex items-center space-x-3">
              <button
                onClick={() => setShowFilters(!showFilters)}
                className={`flex items-center space-x-2 px-3 py-2 rounded-lg transition-colors ${
                  showFilters 
                    ? 'bg-primary-600 text-white' 
                    : 'bg-gray-700 text-gray-300 hover:bg-gray-600'
                }`}
              >
                <Filter className="h-4 w-4" />
                <span>Filters</span>
              </button>
              <button className="flex items-center space-x-2 px-3 py-2 bg-gray-700 text-gray-300 hover:bg-gray-600 rounded-lg transition-colors">
                <Download className="h-4 w-4" />
                <span>Export</span>
              </button>
              <button className="flex items-center space-x-2 px-3 py-2 bg-gray-700 text-gray-300 hover:bg-gray-600 rounded-lg transition-colors">
                <Settings className="h-4 w-4" />
                <span>Settings</span>
              </button>
            </div>
          </div>

          {/* Filter Panel */}
          {showFilters && (
            <div className="mt-4 pt-4 border-t border-gray-700">
              <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                {/* Status Filter */}
                <div>
                  <h3 className="text-sm font-medium text-gray-300 mb-3">Status</h3>
                  <div className="space-y-2">
                    {(['active', 'investigating', 'contained', 'resolved'] as IncidentStatus[]).map(status => (
                      <label key={status} className="flex items-center">
                        <input
                          type="checkbox"
                          checked={filters.status.includes(status)}
                          onChange={() => toggleFilter('status', status)}
                          className="rounded border-gray-600 text-primary-600 focus:ring-primary-500 bg-gray-700"
                        />
                        <span className="ml-2 text-sm text-gray-300 capitalize">{status}</span>
                      </label>
                    ))}
                  </div>
                </div>

                {/* Severity Filter */}
                <div>
                  <h3 className="text-sm font-medium text-gray-300 mb-3">Severity</h3>
                  <div className="space-y-2">
                    {(['critical', 'high', 'medium', 'low'] as IncidentSeverity[]).map(severity => (
                      <label key={severity} className="flex items-center">
                        <input
                          type="checkbox"
                          checked={filters.severity.includes(severity)}
                          onChange={() => toggleFilter('severity', severity)}
                          className="rounded border-gray-600 text-primary-600 focus:ring-primary-500 bg-gray-700"
                        />
                        <span className="ml-2 text-sm text-gray-300 capitalize">{severity}</span>
                      </label>
                    ))}
                  </div>
                </div>
              </div>
              
              <div className="mt-4 flex justify-end">
                <button
                  onClick={clearFilters}
                  className="text-sm text-gray-400 hover:text-white transition-colors"
                >
                  Clear all filters
                </button>
              </div>
            </div>
          )}
        </div>

        {/* Incidents List */}
        <div className="space-y-4">
          {isLoading ? (
            <div className="flex items-center justify-center py-12">
              <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-primary-500"></div>
              <span className="ml-3 text-gray-400">Loading incidents...</span>
            </div>
          ) : filteredIncidents.length === 0 ? (
            <div className="text-center py-12">
              <Activity className="mx-auto h-12 w-12 text-gray-400" />
              <h3 className="mt-2 text-sm font-medium text-gray-300">No incidents found</h3>
              <p className="mt-1 text-sm text-gray-500">
                {incidents.length === 0 ? 'No incidents have been created yet.' : 'No incidents match your current filters.'}
              </p>
            </div>
          ) : (
            filteredIncidents.map(incident => (
              <div key={incident.id} className="bg-gray-800 rounded-lg shadow-lg border border-gray-700">
                <div className="p-6">
                  {/* Header */}
                  <div className="flex items-start justify-between">
                    <div className="flex-1">
                      <div className="flex items-center space-x-3 mb-2">
                        <h3 className="text-lg font-medium text-white">{incident.title}</h3>
                        <span className={`inline-flex items-center px-2 py-1 rounded-full text-xs font-medium border ${getStatusColor(incident.status)}`}>
                          {incident.status}
                        </span>
                        <span className={`inline-flex items-center px-2 py-1 rounded-full text-xs font-medium border ${getSeverityColor(incident.severity)}`}>
                          {incident.severity}
                        </span>
                      </div>
                      <p className="text-gray-300">{incident.description}</p>
                    </div>
                  </div>

                  {/* Details */}
                  <div className="mt-4 grid grid-cols-1 md:grid-cols-3 gap-4">
                    <div className="flex items-center space-x-2">
                      <Clock className="h-4 w-4 text-gray-400" />
                      <span className="text-sm text-gray-400">
                        Created {formatTime(incident.created_at)}
                      </span>
                    </div>
                    <div className="flex items-center space-x-2">
                      <User className="h-4 w-4 text-gray-400" />
                      <span className="text-sm text-gray-400">
                        {incident.assigned_to ? 'Assigned' : 'Unassigned'}
                      </span>
                    </div>
                    <div className="flex items-center space-x-2">
                      <AlertTriangle className="h-4 w-4 text-gray-400" />
                      <span className="text-sm text-gray-400">
                        {incident.related_alerts?.length || 0} related alerts
                      </span>
                    </div>
                  </div>

                  {/* Actions */}
                  <div className="mt-6 flex items-center justify-between pt-4 border-t border-gray-700">
                    <div className="flex items-center space-x-3">
                      <button
                        onClick={() => handleViewIncident(incident)}
                        className="text-sm text-primary-400 hover:text-primary-300 transition-colors"
                      >
                        View Details
                      </button>
                      <button className="text-sm text-gray-400 hover:text-white transition-colors">
                        Add Comment
                      </button>
                    </div>
                    
                    <div className="flex items-center space-x-2">
                      {incident.status === 'active' && (
                        <>
                          <button
                            onClick={() => handleUpdateStatus(incident.id, 'investigating')}
                            className="text-sm bg-yellow-600 hover:bg-yellow-700 text-white px-3 py-1 rounded transition-colors"
                          >
                            Start Investigation
                          </button>
                          <button
                            onClick={() => handleUpdateStatus(incident.id, 'contained')}
                            className="text-sm bg-blue-600 hover:bg-blue-700 text-white px-3 py-1 rounded transition-colors"
                          >
                            Contain
                          </button>
                        </>
                      )}
                      {incident.status === 'investigating' && (
                        <button
                          onClick={() => handleUpdateStatus(incident.id, 'contained')}
                          className="text-sm bg-blue-600 hover:bg-blue-700 text-white px-3 py-1 rounded transition-colors"
                        >
                          Contain
                        </button>
                      )}
                      {incident.status === 'contained' && (
                        <button
                          onClick={() => handleUpdateStatus(incident.id, 'resolved')}
                          className="text-sm bg-green-600 hover:bg-green-700 text-white px-3 py-1 rounded transition-colors"
                        >
                          Resolve
                        </button>
                      )}
                    </div>
                  </div>
                </div>
              </div>
            ))
          )}
        </div>
      </div>
    </DashboardLayout>
  );
}
