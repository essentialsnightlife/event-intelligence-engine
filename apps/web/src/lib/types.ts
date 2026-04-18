export interface Artist {
  name: string;
  normalized_name: string;
  confidence: number;
  source: string;
  spotify_id?: string | null;
  genres: string[];
  overall_confidence?: number | null;
}

export interface EventRecord {
  id: string;
  title: string;
  venue: string;
  city: string;
  date: string;
  doors_time: string;
  summary: string;
  poster_url: string;
  artists: Artist[];
  confidence: number;
  extracted_text: string;
  created_at: string;
}

export interface UploadResponse {
  upload_id: string;
  event: EventRecord;
}
