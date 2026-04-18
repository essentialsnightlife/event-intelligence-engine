from __future__ import annotations

import json
from pathlib import Path


def main() -> None:
    samples = [
        {
            "title": "Poster Draft Event",
            "venue": "Electric Brixton",
            "city": "London",
            "artists": ["Artist Alpha", "Artist Beta"],
        }
    ]
    output_path = Path("data/eval/labels/sample_events.json")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(samples, indent=2))
    print(f"Wrote sample data to {output_path}")


if __name__ == "__main__":
    main()

