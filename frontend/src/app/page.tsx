'use client';
import { useState } from 'react';

export default function Home() {
  const [query, setQuery] = useState('');
  const [results, setResults] = useState<any[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleSearch = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!query) return;
    setLoading(true);
    setError('');
    try {
      const res = await fetch('http://localhost:8000/search/', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ query })
      });
      const data = await res.json();
      if (data.error) throw new Error(data.error);
      
      const formattedResults = data.results.map((x: any) => ({
        url: x.href, title: x.title, desc: x.body
      }));
      setResults(formattedResults);
    } catch (err: any) {
      setError(err.message || 'Search failed');
    } finally {
      setLoading(false);
    }
  };

  const handleAcquire = async (url: string) => {
    try {
      const res = await fetch('http://localhost:8000/forensics/acquire', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ url })
      });
      const data = await res.json();
      if(data.error) throw new Error(data.error);
      alert(`Evidence Acquired! Risk Level: ${data.risk_level} (Score: ${data.risk_score}). See Dashboard.`);
      window.location.href = '/dashboard';
    } catch (err: any) {
      alert(`Acquisition failed: ${err.message}`);
    }
  };

  return (
    <main className="container animate-fade-in" style={{ marginTop: '4rem', display: 'flex', flexDirection: 'column', alignItems: 'center' }}>
      <div style={{ textAlign: 'center', marginBottom: '3rem' }}>
        <h1 style={{ fontSize: '3rem', marginBottom: '1rem' }} className="text-gradient">Immigration Web Forensics</h1>
        <p style={{ fontSize: '1.1rem', color: 'var(--text-secondary)', maxWidth: '600px', margin: '0 auto' }}>
          Real-time detection and forensic preservation of illegal immigration-related web entities.
        </p>
      </div>

      <div className="glass-panel" style={{ width: '100%', maxWidth: '800px', padding: '2rem' }}>
        <form onSubmit={handleSearch} style={{ display: 'flex', gap: '1rem' }}>
          <input 
            type="text" 
            className="search-input" 
            placeholder="Enter keywords, e.g. 'visa indonesia online'..." 
            value={query}
            onChange={(e) => setQuery(e.target.value)}
          />
          <button type="submit" className="btn-primary" disabled={loading} style={{ flexShrink: 0, padding: '0 2rem' }}>
            {loading ? 'Scanning...' : 'Start Scan'}
          </button>
        </form>
        {error && <p style={{ color: 'var(--danger)', marginTop: '1rem' }}>{error}</p>}
      </div>

      {results.length > 0 && (
        <div style={{ width: '100%', maxWidth: '800px', marginTop: '3rem' }} className="animate-fade-in">
          <h3 style={{ marginBottom: '1rem', color: 'var(--text-secondary)' }}>Intelligence Feed</h3>
          <div style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
            {results.map((res: any, idx: number) => (
              <div key={idx} className="glass-panel" style={{ padding: '1.5rem', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                <div style={{ flex: 1, paddingRight: '1rem' }}>
                  <h4 style={{ color: 'var(--accent-primary)', marginBottom: '0.5rem', fontSize: '1.1rem' }}>{res.title}</h4>
                  <p style={{ color: 'var(--text-secondary)', fontSize: '0.85rem', marginBottom: '0.5rem', wordBreak: 'break-all' }}>{res.url}</p>
                  <p style={{ color: 'var(--text-primary)', fontSize: '0.95rem' }}>{res.desc}</p>
                </div>
                <div>
                  <button onClick={() => handleAcquire(res.url)} className="btn-primary" style={{ backgroundColor: 'var(--bg-tertiary)', color: 'var(--text-primary)', border: '1px solid var(--border)' }}>
                    Acquire Evidence
                  </button>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}
    </main>
  );
}
