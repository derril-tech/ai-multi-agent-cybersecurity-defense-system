import { Shield, Cpu, Database, Zap, Eye, Lock, Users, Globe } from 'lucide-react'

export default function AboutPage() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-50 to-gray-100 dark:from-dark-900 dark:to-dark-800">
      {/* Hero Section */}
      <div className="relative overflow-hidden">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-24">
          <div className="text-center">
            <h1 className="text-4xl md:text-6xl font-bold text-gray-900 dark:text-white mb-6">
              About SentinelMesh AI
            </h1>
            <p className="text-xl md:text-2xl text-gray-600 dark:text-gray-300 mb-8 max-w-4xl mx-auto">
              The next generation of cybersecurity defense, powered by AI agents that work together 
              to protect your digital assets across cloud, endpoints, and blockchains.
            </p>
          </div>
        </div>
      </div>

      {/* Mission Section */}
      <div className="py-24 bg-white dark:bg-dark-800">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center mb-16">
            <h2 className="text-3xl md:text-4xl font-bold text-gray-900 dark:text-white mb-4">
              Our Mission
            </h2>
            <p className="text-xl text-gray-600 dark:text-gray-300 max-w-3xl mx-auto">
              To revolutionize cybersecurity by creating an intelligent, multi-agent defense system 
              that provides real-time threat detection, automated response, and comprehensive protection 
              across all digital environments.
            </p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            <div className="text-center">
              <div className="flex justify-center mb-4">
                <Shield className="h-12 w-12 text-primary-600" />
              </div>
              <h3 className="text-xl font-semibold text-gray-900 dark:text-white mb-2">
                Protect
              </h3>
              <p className="text-gray-600 dark:text-gray-300">
                Comprehensive protection across cloud, endpoints, and blockchain environments
              </p>
            </div>
            <div className="text-center">
              <div className="flex justify-center mb-4">
                <Eye className="h-12 w-12 text-primary-600" />
              </div>
              <h3 className="text-xl font-semibold text-gray-900 dark:text-white mb-2">
                Detect
              </h3>
              <p className="text-gray-600 dark:text-gray-300">
                AI-powered threat detection with explainable insights and real-time monitoring
              </p>
            </div>
            <div className="text-center">
              <div className="flex justify-center mb-4">
                <Zap className="h-12 w-12 text-primary-600" />
              </div>
              <h3 className="text-xl font-semibold text-gray-900 dark:text-white mb-2">
                Respond
              </h3>
              <p className="text-gray-600 dark:text-gray-300">
                Automated incident response with human oversight and approval gates
              </p>
            </div>
          </div>
        </div>
      </div>

      {/* Technology Section */}
      <div className="py-24 bg-gray-50 dark:bg-dark-900">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center mb-16">
            <h2 className="text-3xl md:text-4xl font-bold text-gray-900 dark:text-white mb-4">
              Cutting-Edge Technology
            </h2>
            <p className="text-xl text-gray-600 dark:text-gray-300 max-w-3xl mx-auto">
              Built with the latest AI and cybersecurity technologies to provide unmatched 
              protection and intelligence.
            </p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8">
            <div className="security-card p-6 text-center">
              <Cpu className="h-12 w-12 text-primary-600 mx-auto mb-4" />
              <h3 className="text-lg font-semibold text-gray-900 dark:text-white mb-2">
                AI Agents
              </h3>
              <p className="text-gray-600 dark:text-gray-300 text-sm">
                Specialized AI agents working together to analyze threats and coordinate responses
              </p>
            </div>
            <div className="security-card p-6 text-center">
              <Database className="h-12 w-12 text-primary-600 mx-auto mb-4" />
              <h3 className="text-lg font-semibold text-gray-900 dark:text-white mb-2">
                Vector Search
              </h3>
              <p className="text-gray-600 dark:text-gray-300 text-sm">
                Advanced vector similarity search for threat intelligence and pattern recognition
              </p>
            </div>
            <div className="security-card p-6 text-center">
              <Lock className="h-12 w-12 text-primary-600 mx-auto mb-4" />
              <h3 className="text-lg font-semibold text-gray-900 dark:text-white mb-2">
                Blockchain Security
              </h3>
              <p className="text-gray-600 dark:text-gray-300 text-sm">
                Smart contract analysis and on-chain threat detection for DeFi protection
              </p>
            </div>
            <div className="security-card p-6 text-center">
              <Globe className="h-12 w-12 text-primary-600 mx-auto mb-4" />
              <h3 className="text-lg font-semibold text-gray-900 dark:text-white mb-2">
                Multi-Cloud
              </h3>
              <p className="text-gray-600 dark:text-gray-300 text-sm">
                Unified security across AWS, Azure, GCP, and hybrid cloud environments
              </p>
            </div>
          </div>
        </div>
      </div>

      {/* Team Section */}
      <div className="py-24 bg-white dark:bg-dark-800">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center mb-16">
            <h2 className="text-3xl md:text-4xl font-bold text-gray-900 dark:text-white mb-4">
              Our Team
            </h2>
            <p className="text-xl text-gray-600 dark:text-gray-300 max-w-3xl mx-auto">
              Cybersecurity experts, AI researchers, and blockchain specialists working together 
              to build the future of digital defense.
            </p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            <div className="text-center">
              <div className="w-32 h-32 bg-gray-200 dark:bg-dark-700 rounded-full mx-auto mb-4 flex items-center justify-center">
                <Users className="h-16 w-16 text-gray-400" />
              </div>
              <h3 className="text-xl font-semibold text-gray-900 dark:text-white mb-2">
                Security Experts
              </h3>
              <p className="text-gray-600 dark:text-gray-300">
                Former SOC analysts, incident responders, and threat hunters with decades of experience
              </p>
            </div>
            <div className="text-center">
              <div className="w-32 h-32 bg-gray-200 dark:bg-dark-700 rounded-full mx-auto mb-4 flex items-center justify-center">
                <Cpu className="h-16 w-16 text-gray-400" />
              </div>
              <h3 className="text-xl font-semibold text-gray-900 dark:text-white mb-2">
                AI Researchers
              </h3>
              <p className="text-gray-600 dark:text-gray-300">
                Machine learning specialists focused on cybersecurity applications and threat detection
              </p>
            </div>
            <div className="text-center">
              <div className="w-32 h-32 bg-gray-200 dark:bg-dark-700 rounded-full mx-auto mb-4 flex items-center justify-center">
                <Lock className="h-16 w-16 text-gray-400" />
              </div>
              <h3 className="text-xl font-semibold text-gray-900 dark:text-white mb-2">
                Blockchain Specialists
              </h3>
              <p className="text-gray-600 dark:text-gray-300">
                DeFi security experts and smart contract auditors protecting digital assets
              </p>
            </div>
          </div>
        </div>
      </div>

      {/* Values Section */}
      <div className="py-24 bg-gray-50 dark:bg-dark-900">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center mb-16">
            <h2 className="text-3xl md:text-4xl font-bold text-gray-900 dark:text-white mb-4">
              Our Values
            </h2>
            <p className="text-xl text-gray-600 dark:text-gray-300 max-w-3xl mx-auto">
              The principles that guide our mission to protect digital assets and enable secure innovation.
            </p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
            <div className="security-card p-8">
              <h3 className="text-xl font-semibold text-gray-900 dark:text-white mb-4">
                Security First
              </h3>
              <p className="text-gray-600 dark:text-gray-300 mb-4">
                Every decision we make prioritizes the security and protection of our users' assets. 
                We believe in defense-in-depth and continuous monitoring.
              </p>
              <ul className="text-gray-600 dark:text-gray-300 space-y-2">
                <li>• Zero-trust architecture</li>
                <li>• Continuous threat monitoring</li>
                <li>• Proactive defense strategies</li>
              </ul>
            </div>
            <div className="security-card p-8">
              <h3 className="text-xl font-semibold text-gray-900 dark:text-white mb-4">
                Innovation Driven
              </h3>
              <p className="text-gray-600 dark:text-gray-300 mb-4">
                We constantly push the boundaries of what's possible in cybersecurity, 
                leveraging cutting-edge AI and blockchain technologies.
              </p>
              <ul className="text-gray-600 dark:text-gray-300 space-y-2">
                <li>• AI-powered threat detection</li>
                <li>• Multi-agent collaboration</li>
                <li>• Blockchain-native security</li>
              </ul>
            </div>
            <div className="security-card p-8">
              <h3 className="text-xl font-semibold text-gray-900 dark:text-white mb-4">
                Transparency
              </h3>
              <p className="text-gray-600 dark:text-gray-300 mb-4">
                We believe in explainable AI and transparent security practices. 
                Every decision and action is logged and auditable.
              </p>
              <ul className="text-gray-600 dark:text-gray-300 space-y-2">
                <li>• Explainable AI decisions</li>
                <li>• Comprehensive audit trails</li>
                <li>• Open communication</li>
              </ul>
            </div>
            <div className="security-card p-8">
              <h3 className="text-xl font-semibold text-gray-900 dark:text-white mb-4">
                User Empowerment
              </h3>
              <p className="text-gray-600 dark:text-gray-300 mb-4">
                We empower security teams with the tools and intelligence they need 
                to make informed decisions and respond effectively to threats.
              </p>
              <ul className="text-gray-600 dark:text-gray-300 space-y-2">
                <li>• Intuitive user interfaces</li>
                <li>• Actionable intelligence</li>
                <li>• Human-in-the-loop approval</li>
              </ul>
            </div>
          </div>
        </div>
      </div>

      {/* CTA Section */}
      <div className="py-24 bg-primary-600">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
          <h2 className="text-3xl md:text-4xl font-bold text-white mb-4">
            Ready to Transform Your Security?
          </h2>
          <p className="text-xl text-primary-100 mb-8 max-w-2xl mx-auto">
            Join the future of cybersecurity with AI-powered threat detection and response.
          </p>
          <div className="flex flex-col sm:flex-row gap-4 justify-center">
            <button className="bg-white text-primary-600 hover:bg-gray-100 px-8 py-3 rounded-md font-medium text-lg transition-colors duration-200">
              Get Started
            </button>
            <button className="border border-white text-white hover:bg-white hover:text-primary-600 px-8 py-3 rounded-md font-medium text-lg transition-colors duration-200">
              Contact Sales
            </button>
          </div>
        </div>
      </div>
    </div>
  )
}
