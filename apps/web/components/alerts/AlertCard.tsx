'use client';

import { useState } from 'react';
import { 
  AlertTriangle, 
  Clock, 
  User, 
  Eye, 
  MessageSquare, 
  CheckCircle, 
  XCircle,
  ChevronDown,
  ChevronUp,
  ExternalLink
} from 'lucide-react';
import { Alert, AlertSeverity } from '@/types';

interface AlertCardProps {
  alert: Alert;
  onView: (alert: Alert) => void;
  onAcknowledge: (alertId: string) => void;
  onResolve: (alertId: string) => void;
  onAssign: (alertId: string, userId: string) => void;
}

const severityConfig = {
  critical: {
    color: 'bg-red-500',
    textColor: 'text-red-500',
    borderColor: 'border-red-500',
    bgColor: 'bg-red-900/20',
    icon: AlertTriangle,
  },
  high: {
    color: 'bg-orange-500',
    textColor: 'text-orange-500',
    borderColor: 'border-orange-500',
    bgColor: 'bg-orange-900/20',
    icon: AlertTriangle,
  },
  medium: {
    color: 'bg-yellow-500',
    textColor: 'text-yellow-500',
    borderColor: 'border-yellow-500',
    bgColor: 'bg-yellow-900/20',
    icon: AlertTriangle,
  },
  low: {
    color: 'bg-blue-500',
    textColor: 'text-blue-500',
    borderColor: 'border-blue-500',
    bgColor: 'bg-blue-900/20',
    icon: AlertTriangle,
  },
  info: {
    color: 'bg-gray-500',
    textColor: 'text-gray-500',
    borderColor: 'border-gray-500',
    bgColor: 'bg-gray-900/20',
    icon: AlertTriangle,
  },
};

export default function AlertCard({ 
  alert, 
  onView, 
  onAcknowledge, 
  onResolve, 
  onAssign 
}: AlertCardProps) {
  const [isExpanded, setIsExpanded] = useState(false);
  const [isLoading, setIsLoading] = useState(false);

  const config = severityConfig[alert.severity as keyof typeof severityConfig];
  const Icon = config.icon;

  const formatTime = (dateString: string) => {
    const date = new Date(dateString);
    const now = new Date();
    const diffInMinutes = Math.floor((now.getTime() - date.getTime()) / (1000 * 60));
    
    if (diffInMinutes < 1) return 'Just now';
    if (diffInMinutes < 60) return `${diffInMinutes}m ago`;
    if (diffInMinutes < 1440) return `${Math.floor(diffInMinutes / 60)}h ago`;
    return `${Math.floor(diffInMinutes / 1440)}d ago`;
  };

  const handleAction = async (action: () => Promise<void>) => {
    setIsLoading(true);
    try {
      await action();
    } catch (error) {
      console.error('Action failed:', error);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className={`bg-gray-800 border-l-4 ${config.borderColor} rounded-lg shadow-lg transition-all duration-200 hover:shadow-xl`}>
      <div className="p-4">
        {/* Header */}
        <div className="flex items-start justify-between">
          <div className="flex items-start space-x-3 flex-1">
            <div className={`p-2 rounded-lg ${config.bgColor}`}>
              <Icon className={`h-5 w-5 ${config.textColor}`} />
            </div>
            <div className="flex-1 min-w-0">
              <h3 className="text-sm font-medium text-white truncate">
                {alert.title}
              </h3>
              <p className="text-xs text-gray-400 mt-1">
                {alert.source} • {formatTime(alert.created_at)}
              </p>
            </div>
          </div>
          
          <div className="flex items-center space-x-2">
            <span className={`inline-flex items-center px-2 py-1 rounded-full text-xs font-medium ${config.bgColor} ${config.textColor}`}>
              {alert.severity}
            </span>
            <button
              onClick={() => setIsExpanded(!isExpanded)}
              className="text-gray-400 hover:text-white transition-colors"
            >
              {isExpanded ? (
                <ChevronUp className="h-4 w-4" />
              ) : (
                <ChevronDown className="h-4 w-4" />
              )}
            </button>
          </div>
        </div>

        {/* Description */}
        <p className="text-sm text-gray-300 mt-3 line-clamp-2">
          {alert.description}
        </p>

        {/* Expanded Content */}
        {isExpanded && (
          <div className="mt-4 space-y-4">
            {/* Evidence */}
            {alert.evidence && (
              <div>
                <h4 className="text-xs font-medium text-gray-400 uppercase tracking-wide mb-2">
                  Evidence
                </h4>
                <div className="bg-gray-900 rounded-lg p-3">
                  <pre className="text-xs text-gray-300 whitespace-pre-wrap">
                    {JSON.stringify(alert.evidence, null, 2)}
                  </pre>
                </div>
              </div>
            )}

            {/* AI Analysis */}
            {alert.ai_analysis && (
              <div>
                <h4 className="text-xs font-medium text-gray-400 uppercase tracking-wide mb-2">
                  AI Analysis
                </h4>
                <div className="bg-gray-900 rounded-lg p-3">
                  <div className="flex items-center justify-between mb-2">
                    <span className="text-xs text-gray-400">Confidence</span>
                    <span className="text-xs font-medium text-white">
                      {Math.round((alert.confidence_score || 0) * 100)}%
                    </span>
                  </div>
                  <p className="text-xs text-gray-300">
                    {alert.ai_analysis.rationale || 'No analysis available'}
                  </p>
                </div>
              </div>
            )}

            {/* Assignment */}
            <div className="flex items-center justify-between">
              <div className="flex items-center space-x-2">
                <User className="h-4 w-4 text-gray-400" />
                <span className="text-xs text-gray-400">
                  {alert.assigned_to ? 'Assigned' : 'Unassigned'}
                </span>
              </div>
              <div className="flex items-center space-x-2">
                <Clock className="h-4 w-4 text-gray-400" />
                <span className="text-xs text-gray-400">
                  {formatTime(alert.updated_at)}
                </span>
              </div>
            </div>
          </div>
        )}

        {/* Actions */}
        <div className="flex items-center justify-between mt-4 pt-4 border-t border-gray-700">
          <div className="flex items-center space-x-2">
            <button
              onClick={() => onView(alert)}
              className="flex items-center space-x-1 text-xs text-gray-400 hover:text-white transition-colors"
              disabled={isLoading}
            >
              <Eye className="h-3 w-3" />
              <span>View</span>
            </button>
            <button
              onClick={() => handleAction(async () => {
                // TODO: Implement comment functionality
                console.log('Add comment to alert:', alert.id);
              })}
              className="flex items-center space-x-1 text-xs text-gray-400 hover:text-white transition-colors"
              disabled={isLoading}
            >
              <MessageSquare className="h-3 w-3" />
              <span>Comment</span>
            </button>
          </div>

          <div className="flex items-center space-x-2">
            {alert.status === 'open' && (
              <>
                <button
                  onClick={() => handleAction(async () => onAcknowledge(alert.id))}
                  className="flex items-center space-x-1 text-xs bg-yellow-600 hover:bg-yellow-700 text-white px-2 py-1 rounded transition-colors"
                  disabled={isLoading}
                >
                  <CheckCircle className="h-3 w-3" />
                  <span>Acknowledge</span>
                </button>
                <button
                  onClick={() => handleAction(async () => onResolve(alert.id))}
                  className="flex items-center space-x-1 text-xs bg-green-600 hover:bg-green-700 text-white px-2 py-1 rounded transition-colors"
                  disabled={isLoading}
                >
                  <XCircle className="h-3 w-3" />
                  <span>Resolve</span>
                </button>
              </>
            )}
            {alert.status === 'acknowledged' && (
              <button
                onClick={() => handleAction(async () => onResolve(alert.id))}
                className="flex items-center space-x-1 text-xs bg-green-600 hover:bg-green-700 text-white px-2 py-1 rounded transition-colors"
                disabled={isLoading}
              >
                <XCircle className="h-3 w-3" />
                <span>Resolve</span>
              </button>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
