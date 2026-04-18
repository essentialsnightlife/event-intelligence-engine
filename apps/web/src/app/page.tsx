import Link from 'next/link';

export default function HomePage() {
  return (
    <main className="shell">
      <div className="container hero">
        <div className="stack">
          <span className="badge">Poster intelligence vertical slice</span>
          <h1>Turn a flyer into a structured event draft.</h1>
          <p className="muted">
            Upload a poster, run the mocked OCR and resolution pipeline, and
            inspect the resulting event summary in one pass.
          </p>
        </div>
        <div className="hero-grid">
          <section className="panel stack">
            <h2>Included in this scaffold</h2>
            <p className="muted">
              FastAPI orchestration, Supabase-ready config, mocked analysis
              services, React Query, component tests, and end-to-end smoke
              coverage.
            </p>
          </section>
          <section className="panel stack">
            <h2>Start the flow</h2>
            <p className="muted">
              Use the upload screen to send a poster to the API and review the
              parsed artists and confidence signals.
            </p>
            <Link href="/upload" className="button">
              Open Upload Flow
            </Link>
          </section>
        </div>
      </div>
    </main>
  );
}
