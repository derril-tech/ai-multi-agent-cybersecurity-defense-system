import type { Metadata } from 'next'
import { Inter } from 'next/font/google'
import './globals.css'

const inter = Inter({ subsets: ['latin'] })

export const metadata: Metadata = {
  title: 'SentinelMesh AI - Multi-Agent Cybersecurity Defense System',
  description: 'Detect, explain, and respond — across cloud, endpoints, and chains.',
  keywords: 'cybersecurity, AI, blockchain, threat detection, incident response',
  authors: [{ name: 'SentinelMesh Team' }],
  viewport: 'width=device-width, initial-scale=1',
  robots: 'noindex, nofollow', // Security platform - no public indexing
  icons: {
    icon: '/favicon.ico',
    apple: '/apple-touch-icon.png',
  },
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en" className="h-full">
      <body className={`${inter.className} h-full bg-gray-50 dark:bg-dark-900`}>
        {children}
      </body>
    </html>
  )
}
