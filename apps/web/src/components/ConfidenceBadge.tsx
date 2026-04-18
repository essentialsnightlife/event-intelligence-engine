export function ConfidenceBadge({ confidence }: { confidence: number }) {
  const variant =
    confidence >= 0.8
      ? 'confidence-high'
      : confidence >= 0.6
        ? 'confidence-medium'
        : 'confidence-low';

  return (
    <span className={`badge ${variant}`}>
      Confidence {Math.round(confidence * 100)}%
    </span>
  );
}
