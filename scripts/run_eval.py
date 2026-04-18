from __future__ import annotations

import json
from pathlib import Path


def main() -> None:
    labels_path = Path("data/eval/labels/sample_events.json")
    if not labels_path.exists():
        raise SystemExit("No labels found. Run scripts/seed_sample_data.py first.")
    labels = json.loads(labels_path.read_text())
    print(f"Loaded {len(labels)} labeled events")
    print("Evaluation pipeline scaffold complete.")


if __name__ == "__main__":
    main()
