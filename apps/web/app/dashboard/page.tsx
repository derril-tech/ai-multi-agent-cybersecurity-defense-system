import { Shield, AlertTriangle, Activity, TrendingUp, Users, Clock } from 'lucide-react'

export default function DashboardPage() {
  return (
    <div className="min-h-screen bg-gray-50 dark:bg-dark-900">
      {/* Header */}
      <div className="bg-white dark:bg-dark-800 shadow-sm border-b border-gray-200 dark:border-dark-700">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
          <h1 className="text-2xl font-bold text-gray-900 dark:text-white">
            Security Dashboard
          </h1>
          <p className="mt-1 text-sm text-gray-500 dark:text-gray-400">
            Real-time security monitoring and threat intelligence
          </p>
        </div>
      </div>

      {/* Main Content */}
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Stats Overview */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
          <div className="security-card p-6">
            <div className="flex items-center">
              <div className="flex-shrink-0">
                <AlertTriangle className="h-8 w-8 text-security-critical" />
              </div>
              <div className="ml-4">
                <p className="text-sm font-medium text-gray-500 dark:text-gray-400">
                  Active Alerts
                </p>
                <p className="text-2xl font-semibold text-gray-900 dark:text-white">
                  24
                </p>
              </div>
            </div>
            <div className="mt-4">
              <span className="text-sm text-security-critical font-medium">
                +12% from yesterday
              </span>
            </div>
          </div>

          <div className="security-card p-6">
            <div className="flex items-center">
              <div className="flex-shrink-0">
                <Shield className="h-8 w-8 text-security-success" />
              </div>
              <div className="ml-4">
                <p className="text-sm font-medium text-gray-500 dark:text-gray-400">
                  Security Score
                </p>
                <p className="text-2xl font-semibold text-gray-900 dark:text-white">
                  87%
                </p>
              </div>
            </div>
            <div className="mt-4">
              <span className="text-sm text-security-success font-medium">
                +3% from last week
              </span>
            </div>
          </div>

          <div className="security-card p-6">
            <div className="flex items-center">
              <div className="flex-shrink-0">
                <Activity className="h-8 w-8 text-primary-600" />
              </div>
              <div className="ml-4">
                <p className="text-sm font-medium text-gray-500 dark:text-gray-400">
                  Incidents
                </p>
                <p className="text-2xl font-semibold text-gray-900 dark:text-white">
                  3
                </p>
              </div>
            </div>
            <div className="mt-4">
              <span className="text-sm text-gray-500 dark:text-gray-400">
                All contained
              </span>
            </div>
          </div>

          <div className="security-card p-6">
            <div className="flex items-center">
              <div className="flex-shrink-0">
                <Clock className="h-8 w-8 text-security-info" />
              </div>
              <div className="ml-4">
                <p className="text-sm font-medium text-gray-500 dark:text-gray-400">
                  MTTR
                </p>
                <p className="text-2xl font-semibold text-gray-900 dark:text-white">
                  2.3h
                </p>
              </div>
            </div>
            <div className="mt-4">
              <span className="text-sm text-security-info font-medium">
                -15% improvement
              </span>
            </div>
          </div>
        </div>

        {/* Recent Alerts */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 mb-8">
          <div className="security-card">
            <div className="px-6 py-4 border-b border-gray-200 dark:border-dark-700">
              <h3 className="text-lg font-medium text-gray-900 dark:text-white">
                Recent Alerts
              </h3>
            </div>
            <div className="p-6">
              <div className="space-y-4">
                <div className="flex items-center justify-between">
                  <div>
                    <p className="text-sm font-medium text-gray-900 dark:text-white">
                      Suspicious Login Attempt
                    </p>
                    <p className="text-sm text-gray-500 dark:text-gray-400">
                      Multiple failed login attempts detected
                    </p>
                  </div>
                  <span className="status-high">High</span>
                </div>
                <div className="flex items-center justify-between">
                  <div>
                    <p className="text-sm font-medium text-gray-900 dark:text-white">
                      Unusual Network Activity
                    </p>
                    <p className="text-sm text-gray-500 dark:text-gray-400">
                      Large data transfer to external IP
                    </p>
                  </div>
                  <span className="status-medium">Medium</span>
                </div>
                <div className="flex items-center justify-between">
                  <div>
                    <p className="text-sm font-medium text-gray-900 dark:text-white">
                      Malware Detection
                    </p>
                    <p className="text-sm text-gray-500 dark:text-gray-400">
                      Potential malware file detected
                    </p>
                  </div>
                  <span className="status-critical">Critical</span>
                </div>
              </div>
              <div className="mt-4">
                <button className="text-sm text-primary-600 hover:text-primary-500 font-medium">
                  View all alerts →
                </button>
              </div>
            </div>
          </div>

          <div className="security-card">
            <div className="px-6 py-4 border-b border-gray-200 dark:border-dark-700">
              <h3 className="text-lg font-medium text-gray-900 dark:text-white">
                Active Incidents
              </h3>
            </div>
            <div className="p-6">
              <div className="space-y-4">
                <div className="flex items-center justify-between">
                  <div>
                    <p className="text-sm font-medium text-gray-900 dark:text-white">
                      Data Breach Investigation
                    </p>
                    <p className="text-sm text-gray-500 dark:text-gray-400">
                      Investigating potential data exfiltration
                    </p>
                  </div>
                  <span className="text-sm text-security-high font-medium">
                    Investigating
                  </span>
                </div>
                <div className="flex items-center justify-between">
                  <div>
                    <p className="text-sm font-medium text-gray-900 dark:text-white">
                      Ransomware Response
                    </p>
                    <p className="text-sm text-gray-500 dark:text-gray-400">
                      Containing ransomware spread
                    </p>
                  </div>
                  <span className="text-sm text-security-success font-medium">
                    Contained
                  </span>
                </div>
              </div>
              <div className="mt-4">
                <button className="text-sm text-primary-600 hover:text-primary-500 font-medium">
                  View all incidents →
                </button>
              </div>
            </div>
          </div>
        </div>

        {/* Quick Actions */}
        <div className="security-card">
          <div className="px-6 py-4 border-b border-gray-200 dark:border-dark-700">
            <h3 className="text-lg font-medium text-gray-900 dark:text-white">
              Quick Actions
            </h3>
          </div>
          <div className="p-6">
            <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
              <button className="btn-primary">
                <Shield className="h-5 w-5 mr-2" />
                Run Security Scan
              </button>
              <button className="btn-secondary">
                <TrendingUp className="h-5 w-5 mr-2" />
                View Reports
              </button>
              <button className="btn-secondary">
                <Users className="h-5 w-5 mr-2" />
                Manage Users
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}
