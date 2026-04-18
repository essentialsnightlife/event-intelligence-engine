import { render, screen } from '@testing-library/react';
import { describe, expect, it } from 'vitest';
import { ConfidenceBadge } from './ConfidenceBadge';

describe('ConfidenceBadge', () => {
  it('renders percentage text', () => {
    render(<ConfidenceBadge confidence={0.83} />);

    expect(screen.getByText('Confidence 83%')).toBeInTheDocument();
  });
});
