import type { Metadata } from 'next';
import './globals.css';

export const metadata: Metadata = {
  title: 'IFWIS - Immigration Forensic Web Intelligence System',
  description: 'Forensic platform for tracking and analyzing illegal immigration-related websites.',
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="id">
      <body>
        <nav style={{ padding: '1.5rem 2rem', borderBottom: '1px solid var(--border)' }}>
          <div className="container" style={{ display: 'flex', alignItems: 'center', padding: '0', margin: '0 auto' }}>
            <h2 className="text-gradient" style={{ margin: 0, fontSize: '1.5rem', letterSpacing: '-0.5px' }}>IFWIS</h2>
            <div style={{ marginLeft: 'auto', display: 'flex', gap: '1.5rem', color: 'var(--text-secondary)' }}>
              <span style={{ cursor: 'pointer', transition: 'color 0.2s' }} onMouseOver={(e) => e.currentTarget.style.color = 'var(--text-primary)'} onMouseOut={(e) => e.currentTarget.style.color = 'var(--text-secondary)'}>Dashboard</span>
              <span style={{ cursor: 'pointer', transition: 'color 0.2s' }} onMouseOver={(e) => e.currentTarget.style.color = 'var(--text-primary)'} onMouseOut={(e) => e.currentTarget.style.color = 'var(--text-secondary)'}>Investigations</span>
              <span style={{ cursor: 'pointer', transition: 'color 0.2s' }} onMouseOver={(e) => e.currentTarget.style.color = 'var(--text-primary)'} onMouseOut={(e) => e.currentTarget.style.color = 'var(--text-secondary)'}>Settings</span>
            </div>
          </div>
        </nav>
        {children}
      </body>
    </html>
  );
}
