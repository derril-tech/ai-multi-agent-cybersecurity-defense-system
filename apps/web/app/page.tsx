import Link from 'next/link'
import { Shield, Cpu, Database, Zap, Eye, Lock } from 'lucide-react'

export default function HomePage() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-50 to-gray-100 dark:from-dark-900 dark:to-dark-800">
      {/* Hero Section */}
      <div className="relative overflow-hidden">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-24">
          <div className="text-center">
            <h1 className="text-4xl md:text-6xl font-bold text-gray-900 dark:text-white mb-6">
              SentinelMesh AI
            </h1>
            <p className="text-xl md:text-2xl text-gray-600 dark:text-gray-300 mb-8">
              Multi-Agent Cybersecurity Defense System
            </p>
            <p className="text-lg text-gray-500 dark:text-gray-400 mb-12 max-w-3xl mx-auto">
              Detect, explain, and respond — across cloud, endpoints, and chains. 
              Built with AI agents that provide explainable detections and approval-gated responses.
            </p>
            
            <div className="flex flex-col sm:flex-row gap-4 justify-center">
              <Link 
                href="/dashboard" 
                className="btn-primary text-lg px-8 py-3"
              >
                Launch Dashboard
              </Link>
              <Link 
                href="/about" 
                className="btn-secondary text-lg px-8 py-3"
              >
                Learn More
              </Link>
            </div>
          </div>
        </div>
      </div>

      {/* Features Section */}
      <div className="py-24 bg-white dark:bg-dark-800">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center mb-16">
            <h2 className="text-3xl md:text-4xl font-bold text-gray-900 dark:text-white mb-4">
              Core Capabilities
            </h2>
            <p className="text-xl text-gray-600 dark:text-gray-300">
              Comprehensive cybersecurity defense across multiple domains
            </p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
            {/* Feature 1: Telemetry Fusion */}
            <div className="security-card p-6">
              <div className="flex items-center mb-4">
                <Database className="h-8 w-8 text-primary-600 mr-3" />
                <h3 className="text-xl font-semibold text-gray-900 dark:text-white">
                  Telemetry Fusion
                </h3>
              </div>
              <p className="text-gray-600 dark:text-gray-300">
                Ingest SIEM, EDR, NDR, cloud logs, identity, and on-chain mempool streams 
                for comprehensive threat visibility.
              </p>
            </div>

            {/* Feature 2: On-Chain Defense */}
            <div className="security-card p-6">
              <div className="flex items-center mb-4">
                <Lock className="h-8 w-8 text-primary-600 mr-3" />
                <h3 className="text-xl font-semibold text-gray-900 dark:text-white">
                  On-Chain Defense
                </h3>
              </div>
              <p className="text-gray-600 dark:text-gray-300">
                Monitor wallets, contracts, bridges, DEX pairs; detect flash-loans, 
                rug-pulls, and price manipulation patterns.
              </p>
            </div>

            {/* Feature 3: Smart Contract Analysis */}
            <div className="security-card p-6">
              <div className="flex items-center mb-4">
                <Cpu className="h-8 w-8 text-primary-600 mr-3" />
                <h3 className="text-xl font-semibold text-gray-900 dark:text-white">
                  Smart Contract Analysis
                </h3>
              </div>
              <p className="text-gray-600 dark:text-gray-300">
                Static and symbolic analysis with SWC mapping, invariant testing, 
                and upgrade safety gates.
              </p>
            </div>

            {/* Feature 4: Agentic Triage */}
            <div className="security-card p-6">
              <div className="flex items-center mb-4">
                <Shield className="h-8 w-8 text-primary-600 mr-3" />
                <h3 className="text-xl font-semibold text-gray-900 dark:text-white">
                  Agentic Triage & Hunt
                </h3>
              </div>
              <p className="text-gray-600 dark:text-gray-300">
                Auto-enrich IOCs, correlate with ATT&CK techniques, graph neighboring 
                events, and prioritize by risk.
              </p>
            </div>

            {/* Feature 5: Response Orchestration */}
            <div className="security-card p-6">
              <div className="flex items-center mb-4">
                <Zap className="h-8 w-8 text-primary-600 mr-3" />
                <h3 className="text-xl font-semibold text-gray-900 dark:text-white">
                  Response Orchestration
                </h3>
              </div>
              <p className="text-gray-600 dark:text-gray-300">
                Guard-railed playbooks for isolate host, rotate keys, revoke approvals, 
                with approval gates for safety.
              </p>
            </div>

            {/* Feature 6: Governance & Explainability */}
            <div className="security-card p-6">
              <div className="flex items-center mb-4">
                <Eye className="h-8 w-8 text-primary-600 mr-3" />
                <h3 className="text-xl font-semibold text-gray-900 dark:text-white">
                  Governance & Explainability
                </h3>
              </div>
              <p className="text-gray-600 dark:text-gray-300">
                All findings include evidence, detection logic, confidence, and citations 
                to rules and runbooks.
              </p>
            </div>
          </div>
        </div>
      </div>

      {/* CTA Section */}
      <div className="py-24 bg-primary-600">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
          <h2 className="text-3xl md:text-4xl font-bold text-white mb-4">
            Ready to Secure Your Digital Assets?
          </h2>
          <p className="text-xl text-primary-100 mb-8 max-w-2xl mx-auto">
            Join the next generation of cybersecurity defense with AI-powered 
            threat detection and response.
          </p>
          <Link 
            href="/dashboard" 
            className="bg-white text-primary-600 hover:bg-gray-100 px-8 py-3 rounded-md font-medium text-lg transition-colors duration-200"
          >
            Get Started Now
          </Link>
        </div>
      </div>
    </div>
  )
}
