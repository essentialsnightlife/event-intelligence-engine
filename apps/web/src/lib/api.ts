import { EventRecord, UploadResponse } from './types';

const API_URL = process.env.NEXT_PUBLIC_API_URL ?? 'http://localhost:8000';

export async function createUpload(file: File): Promise<UploadResponse> {
  const formData = new FormData();
  formData.append('file', file);

  const response = await fetch(`${API_URL}/uploads`, {
    method: 'POST',
    body: formData
  });

  if (!response.ok) {
    throw new Error('Upload failed');
  }

  return response.json();
}

export async function fetchEvent(id: string): Promise<EventRecord> {
  const response = await fetch(`${API_URL}/events/${id}`, {
    cache: 'no-store'
  });

  if (!response.ok) {
    throw new Error('Event fetch failed');
  }

  return response.json();
}
