'use client';

import { useMutation } from '@tanstack/react-query';
import { useRouter } from 'next/navigation';
import { useState } from 'react';
import { createUpload } from '@/lib/api';

export function UploadForm() {
  const router = useRouter();
  const [file, setFile] = useState<File | null>(null);
  const mutation = useMutation({
    mutationFn: (poster: File) => createUpload(poster),
    onSuccess: (response) => {
      router.push(`/events/${response.event.id}`);
    }
  });

  return (
    <form
      className="panel stack"
      onSubmit={(event) => {
        event.preventDefault();
        if (file) {
          mutation.mutate(file);
        }
      }}
    >
      <div className="field">
        <label htmlFor="poster">Poster image</label>
        <input
          id="poster"
          name="poster"
          type="file"
          accept="image/*"
          onChange={(event) => setFile(event.target.files?.[0] ?? null)}
        />
      </div>
      <p className="muted">
        Use any sample poster. The current slice returns deterministic mocked
        analysis.
      </p>
      {mutation.isError ? (
        <p className="error">
          Upload failed. Check the API configuration and try again.
        </p>
      ) : null}
      <button
        className="button"
        type="submit"
        disabled={!file || mutation.isPending}
      >
        {mutation.isPending ? 'Analyzing...' : 'Upload Poster'}
      </button>
    </form>
  );
}
