'use client';

import Link from 'next/link';
import { useParams } from 'next/navigation';
import { useQuery } from '@tanstack/react-query';
import { fetchEvent } from '@/lib/api';
import { ArtistList } from '@/components/ArtistList';
import { ConfidenceBadge } from '@/components/ConfidenceBadge';
import { EventSummary } from '@/components/EventSummary';

export default function EventDetailsPage() {
  const params = useParams<{ id: string }>();
  const eventId = Array.isArray(params?.id) ? params.id[0] : params?.id;
  const { data, isLoading, isError } = useQuery({
    queryKey: ['event', eventId],
    queryFn: () => fetchEvent(eventId ?? ''),
    enabled: Boolean(eventId)
  });

  return (
    <main className="shell">
      <div className="container stack">
        <Link href="/upload" className="button secondary">
          Back to Upload
        </Link>
        {isLoading && <p className="muted">Loading analyzed event...</p>}
        {isError && <p className="error">Unable to load the event details.</p>}
        {data ? (
          <div className="event-grid">
            <section className="panel stack">
              <div className="stack">
                <span className="badge">Analyzed Event</span>
                <h1>{data.title}</h1>
                <div className="meta">
                  <span>{data.venue}</span>
                  <span>{data.city}</span>
                  <span>{data.date}</span>
                </div>
                <ConfidenceBadge confidence={data.confidence} />
              </div>
              <EventSummary event={data} />
            </section>
            <section className="panel stack">
              <h2>Artists</h2>
              <ArtistList artists={data.artists} />
            </section>
          </div>
        ) : null}
      </div>
    </main>
  );
}
