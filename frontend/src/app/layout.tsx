import './globals.css'
import type { Metadata } from 'next'

export const metadata: Metadata = {
  title: 'AI Resume Screening',
  description: 'AI-powered resume screening and recruiter dashboard',
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  )
}
