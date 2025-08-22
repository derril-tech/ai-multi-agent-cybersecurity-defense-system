'use client';

import { useState, useEffect } from 'react';
import { 
  AlertTriangle, 
  Filter, 
  Search, 
  Plus, 
  RefreshCw,
  Download,
  Settings
} from 'lucide-react';
import AlertCard from '@/components/alerts/AlertCard';
import DashboardLayout from '@/components/layout/DashboardLayout';
import { Alert, AlertSeverity, AlertStatus, AlertSource } from '@/types';
import { api } from '@/lib/api';

export default function AlertsPage() {
  const [alerts, setAlerts] = useState<Alert[]>([]);
  const [filteredAlerts, setFilteredAlerts] = useState<Alert[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [searchTerm, setSearchTerm] = useState('');
  const [filters, setFilters] = useState({
    severity: [] as AlertSeverity[],
    status: [] as AlertStatus[],
    source: [] as AlertSource[],
  });
  const [showFilters, setShowFilters] = useState(false);

  // Load alerts on component mount
  useEffect(() => {
    loadAlerts();
  }, []);

  // Filter alerts when search term or filters change
  useEffect(() => {
    let filtered = alerts;

    // Apply search filter
    if (searchTerm) {
      filtered = filtered.filter(alert =>
        alert.title.toLowerCase().includes(searchTerm.toLowerCase()) ||
        alert.description.toLowerCase().includes(searchTerm.toLowerCase())
      );
    }

    // Apply severity filter
    if (filters.severity.length > 0) {
      filtered = filtered.filter(alert => filters.severity.includes(alert.severity));
    }

    // Apply status filter
    if (filters.status.length > 0) {
      filtered = filtered.filter(alert => filters.status.includes(alert.status));
    }

    // Apply source filter
    if (filters.source.length > 0) {
      filtered = filtered.filter(alert => filters.source.includes(alert.source));
    }

    setFilteredAlerts(filtered);
  }, [alerts, searchTerm, filters]);

  const loadAlerts = async () => {
    setIsLoading(true);
    try {
      const response = await api.alerts.list({});
      if (response.success) {
        setAlerts(response.data || []);
      }
    } catch (error) {
      console.error('Failed to load alerts:', error);
    } finally {
      setIsLoading(false);
    }
  };

  const handleViewAlert = (alert: Alert) => {
    // TODO: Navigate to alert detail page
    console.log('View alert:', alert.id);
  };

  const handleAcknowledgeAlert = async (alertId: string) => {
    try {
      const response = await api.alerts.update(alertId, { status: 'acknowledged' });
      if (response.success) {
        setAlerts(prev => prev.map(alert => 
          alert.id === alertId 
            ? { ...alert, status: 'acknowledged' }
            : alert
        ));
      }
    } catch (error) {
      console.error('Failed to acknowledge alert:', error);
    }
  };

  const handleResolveAlert = async (alertId: string) => {
    try {
      const response = await api.alerts.update(alertId, { status: 'resolved' });
      if (response.success) {
        setAlerts(prev => prev.map(alert => 
          alert.id === alertId 
            ? { ...alert, status: 'resolved' }
            : alert
        ));
      }
    } catch (error) {
      console.error('Failed to resolve alert:', error);
    }
  };

  const handleAssignAlert = async (alertId: string, userId: string) => {
    try {
      const response = await api.alerts.update(alertId, { assigned_to: userId });
      if (response.success) {
        setAlerts(prev => prev.map(alert => 
          alert.id === alertId 
            ? { ...alert, assigned_to: userId }
            : alert
        ));
      }
    } catch (error) {
      console.error('Failed to assign alert:', error);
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
      severity: [],
      status: [],
      source: [],
    });
    setSearchTerm('');
  };

  const getAlertStats = () => {
    const total = alerts.length;
    const critical = alerts.filter(a => a.severity === 'critical').length;
    const high = alerts.filter(a => a.severity === 'high').length;
    const open = alerts.filter(a => a.status === 'open').length;
    const acknowledged = alerts.filter(a => a.status === 'acknowledged').length;

    return { total, critical, high, open, acknowledged };
  };

  const stats = getAlertStats();

  return (
    <DashboardLayout>
      <div className="space-y-6">
        {/* Header */}
        <div className="flex items-center justify-between">
          <div>
            <h1 className="text-2xl font-bold text-white">Alerts</h1>
            <p className="text-gray-400 mt-1">
              Monitor and manage security alerts across your infrastructure
            </p>
          </div>
          <div className="flex items-center space-x-3">
            <button
              onClick={loadAlerts}
              disabled={isLoading}
              className="flex items-center space-x-2 px-3 py-2 bg-gray-700 hover:bg-gray-600 text-white rounded-lg transition-colors disabled:opacity-50"
            >
              <RefreshCw className={`h-4 w-4 ${isLoading ? 'animate-spin' : ''}`} />
              <span>Refresh</span>
            </button>
            <button className="flex items-center space-x-2 px-3 py-2 bg-primary-600 hover:bg-primary-700 text-white rounded-lg transition-colors">
              <Plus className="h-4 w-4" />
              <span>New Alert</span>
            </button>
          </div>
        </div>

        {/* Stats */}
        <div className="grid grid-cols-1 md:grid-cols-5 gap-4">
          <div className="bg-gray-800 rounded-lg p-4">
            <div className="flex items-center">
              <AlertTriangle className="h-8 w-8 text-gray-400" />
              <div className="ml-3">
                <p className="text-sm font-medium text-gray-400">Total Alerts</p>
                <p className="text-2xl font-bold text-white">{stats.total}</p>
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
          <div className="bg-yellow-900/20 border border-yellow-500/50 rounded-lg p-4">
            <div className="flex items-center">
              <AlertTriangle className="h-8 w-8 text-yellow-500" />
              <div className="ml-3">
                <p className="text-sm font-medium text-gray-400">Open</p>
                <p className="text-2xl font-bold text-yellow-500">{stats.open}</p>
              </div>
            </div>
          </div>
          <div className="bg-blue-900/20 border border-blue-500/50 rounded-lg p-4">
            <div className="flex items-center">
              <AlertTriangle className="h-8 w-8 text-blue-500" />
              <div className="ml-3">
                <p className="text-sm font-medium text-gray-400">Acknowledged</p>
                <p className="text-2xl font-bold text-blue-500">{stats.acknowledged}</p>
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
                  placeholder="Search alerts..."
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
              <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
                {/* Severity Filter */}
                <div>
                  <h3 className="text-sm font-medium text-gray-300 mb-3">Severity</h3>
                  <div className="space-y-2">
                    {(['critical', 'high', 'medium', 'low', 'info'] as AlertSeverity[]).map(severity => (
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

                {/* Status Filter */}
                <div>
                  <h3 className="text-sm font-medium text-gray-300 mb-3">Status</h3>
                  <div className="space-y-2">
                    {(['open', 'acknowledged', 'resolved', 'false_positive'] as AlertStatus[]).map(status => (
                      <label key={status} className="flex items-center">
                        <input
                          type="checkbox"
                          checked={filters.status.includes(status)}
                          onChange={() => toggleFilter('status', status)}
                          className="rounded border-gray-600 text-primary-600 focus:ring-primary-500 bg-gray-700"
                        />
                        <span className="ml-2 text-sm text-gray-300 capitalize">{status.replace('_', ' ')}</span>
                      </label>
                    ))}
                  </div>
                </div>

                {/* Source Filter */}
                <div>
                  <h3 className="text-sm font-medium text-gray-300 mb-3">Source</h3>
                  <div className="space-y-2">
                    {(['siem', 'edr', 'ndr', 'cloud', 'blockchain', 'manual'] as AlertSource[]).map(source => (
                      <label key={source} className="flex items-center">
                        <input
                          type="checkbox"
                          checked={filters.source.includes(source)}
                          onChange={() => toggleFilter('source', source)}
                          className="rounded border-gray-600 text-primary-600 focus:ring-primary-500 bg-gray-700"
                        />
                        <span className="ml-2 text-sm text-gray-300 capitalize">{source}</span>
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

        {/* Alerts List */}
        <div className="space-y-4">
          {isLoading ? (
            <div className="flex items-center justify-center py-12">
              <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-primary-500"></div>
              <span className="ml-3 text-gray-400">Loading alerts...</span>
            </div>
          ) : filteredAlerts.length === 0 ? (
            <div className="text-center py-12">
              <AlertTriangle className="mx-auto h-12 w-12 text-gray-400" />
              <h3 className="mt-2 text-sm font-medium text-gray-300">No alerts found</h3>
              <p className="mt-1 text-sm text-gray-500">
                {alerts.length === 0 ? 'No alerts have been created yet.' : 'No alerts match your current filters.'}
              </p>
            </div>
          ) : (
            filteredAlerts.map(alert => (
              <AlertCard
                key={alert.id}
                alert={alert}
                onView={handleViewAlert}
                onAcknowledge={handleAcknowledgeAlert}
                onResolve={handleResolveAlert}
                onAssign={handleAssignAlert}
              />
            ))
          )}
        </div>
      </div>
    </DashboardLayout>
  );
}
