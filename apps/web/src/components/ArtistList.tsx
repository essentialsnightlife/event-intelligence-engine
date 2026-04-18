import { Artist } from '@/lib/types';
import { ConfidenceBadge } from './ConfidenceBadge';

export function ArtistList({ artists }: { artists: Artist[] }) {
  return (
    <ul className="list">
      {artists.map((artist) => (
        <li className="list-item" key={artist.normalized_name}>
          <div className="stack">
            <strong>{artist.name}</strong>
            <span className="muted">
              {artist.spotify_id ?? 'No Spotify match yet'}
            </span>
          </div>
          <ConfidenceBadge confidence={artist.confidence} />
        </li>
      ))}
    </ul>
  );
}
