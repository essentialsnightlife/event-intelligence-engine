import { EventRecord } from '@/lib/types';

export function EventSummary({ event }: { event: EventRecord }) {
  return (
    <div className="stack">
      <div className="meta">
        <span>Doors {event.doors_time}</span>
        <span>{event.poster_url}</span>
      </div>
      <p>{event.summary}</p>
      <div className="panel stack">
        <h3>Extracted OCR Text</h3>
        <pre style={{ margin: 0, whiteSpace: 'pre-wrap' }}>
          {event.extracted_text}
        </pre>
      </div>
    </div>
  );
}
