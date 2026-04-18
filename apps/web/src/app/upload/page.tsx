'use client';

import { UploadForm } from '@/components/UploadForm';

export default function UploadPage() {
  return (
    <main className="shell">
      <div className="container">
        <section className="hero">
          <div className="stack">
            <span className="badge">Upload Flow</span>
            <h1>Poster upload and analysis</h1>
            <p className="muted">
              The API stores the file, runs the mocked OCR pipeline, and returns
              a draft event with artist confidence scores.
            </p>
          </div>
          <UploadForm />
        </section>
      </div>
    </main>
  );
}
