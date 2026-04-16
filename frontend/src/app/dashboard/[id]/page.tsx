'use client';
import { useState, useEffect } from 'react';
import { useParams, useRouter } from 'next/navigation';
import Link from 'next/link';

export default function ForensicDetail() {
  const { id } = useParams();
  const router = useRouter();
  const [data, setData] = useState<any>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetch(`http://localhost:8000/forensics/detail/${id}`)
      .then(res => {
        if (!res.ok) throw new Error('Not found');
        return res.json();
      })
      .then(d => {
        setData(d);
        setLoading(false);
      })
      .catch(e => {
        console.error(e);
        router.push('/dashboard');
      });
  }, [id, router]);

  if (loading) return <main className="container"><p style={{marginTop: '4rem', textAlign: 'center'}}>Loading Deep Forensic Data...</p></main>;

  return (
    <main className="container animate-fade-in" style={{ marginTop: '2rem' }}>
      <div style={{ marginBottom: '2rem' }}>
        <Link href="/dashboard" style={{ color: 'var(--text-secondary)', display: 'inline-block', marginBottom: '1rem' }}>
          &larr; Back to Dashboard
        </Link>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start' }}>
          <div>
            <h1 style={{ fontSize: '2rem', marginBottom: '0.5rem' }}>Observation Report <span style={{ color: 'var(--accent-primary)' }}>#{data.id}</span></h1>
            <p style={{ color: 'var(--text-secondary)', fontSize: '1.2rem' }}>{data.domain}</p>
          </div>
          <a href={`http://localhost:8000/report/${data.id}`} target="_blank" rel="noopener noreferrer" className="btn-primary" style={{ display: 'inline-block', textAlign: 'center' }}>
            Export PDF Report
          </a>
        </div>
      </div>

      <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '2rem' }}>
        <div style={{ display: 'flex', flexDirection: 'column', gap: '2rem' }}>
          {/* Metadata Block */}
          <div className="glass-panel" style={{ padding: '2rem' }}>
            <h3 style={{ marginBottom: '1.5rem', borderBottom: '1px solid var(--border)', paddingBottom: '0.5rem' }}>Forensic Integrity & Risk</h3>
            
            <div style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
              <div style={{ display: 'flex', justifyContent: 'space-between' }}>
                <span style={{ color: 'var(--text-secondary)' }}>Risk Score</span>
                <span style={{ fontWeight: 600, color: data.risk_level === 'High' ? 'var(--danger)' : 'var(--success)' }}>{data.risk_score}/100 ({data.risk_level})</span>
              </div>
              <div style={{ display: 'flex', justifyContent: 'space-between' }}>
                <span style={{ color: 'var(--text-secondary)' }}>Target URL</span>
                <a href={data.url} target="_blank" rel="noreferrer" style={{ color: 'var(--accent-primary)' }}>{data.url}</a>
              </div>
              <div style={{ display: 'flex', justifyContent: 'space-between' }}>
                <span style={{ color: 'var(--text-secondary)' }}>Target IP</span>
                <span style={{ fontFamily: 'monospace' }}>{data.ip_address || 'Unknown'}</span>
              </div>
              <div style={{ display: 'flex', justifyContent: 'space-between' }}>
                <span style={{ color: 'var(--text-secondary)' }}>Acquisition Time</span>
                <span>{new Date(data.timestamp).toLocaleString()}</span>
              </div>
              <div style={{ display: 'flex', flexDirection: 'column', gap: '0.5rem', marginTop: '1rem' }}>
                <span style={{ color: 'var(--text-secondary)' }}>SHA-256 Hash Evidence Integrity</span>
                <div style={{ background: 'var(--bg-secondary)', padding: '1rem', borderRadius: '8px', wordBreak: 'break-all', fontFamily: 'monospace', fontSize: '0.9rem' }}>
                  {data.sha256_hash}
                </div>
              </div>
            </div>
          </div>

          <div className="glass-panel" style={{ padding: '2rem' }}>
            <h3 style={{ marginBottom: '1.5rem', borderBottom: '1px solid var(--border)', paddingBottom: '0.5rem' }}>WHOIS Registration</h3>
            <pre style={{ whiteSpace: 'pre-wrap', maxHeight: '300px', overflowY: 'auto', fontSize: '0.85rem', color: 'var(--text-secondary)' }}>
              {data.whois_info || 'No WHOIS data available'}
            </pre>
          </div>
        </div>

        <div style={{ display: 'flex', flexDirection: 'column', gap: '2rem' }}>
          <div className="glass-panel" style={{ padding: '2rem' }}>
            <h3 style={{ marginBottom: '1.5rem', borderBottom: '1px solid var(--border)', paddingBottom: '0.5rem' }}>Visual Evidence</h3>
            <div style={{ background: 'var(--bg-secondary)', width: '100%', height: '300px', borderRadius: '8px', display: 'flex', alignItems: 'center', justifyContent: 'center', color: 'var(--text-secondary)' }}>
              Screenshot Preview Captured (Check DB/File System)
            </div>
          </div>

          <div className="glass-panel" style={{ padding: '2rem' }}>
            <h3 style={{ marginBottom: '1.5rem', borderBottom: '1px solid var(--border)', paddingBottom: '0.5rem' }}>DNS Intelligence</h3>
            <pre style={{ whiteSpace: 'pre-wrap', maxHeight: '200px', overflowY: 'auto', fontSize: '0.85rem', color: 'var(--text-secondary)' }}>
              {JSON.stringify(data.dns_records, null, 2)}
            </pre>
          </div>
        </div>
      </div>
    </main>
  );
}
