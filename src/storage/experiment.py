import json
import re
from datetime import datetime
from pathlib import Path


def create_experiment_directory(query: str) -> Path:
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    safe_query = re.sub(
        r"[^\w-]+",
        "-",
        query.lower()
    ).strip("-")[:80] or "search"

    base_name = f"{timestamp}_{safe_query}"
    experiment_dir = Path("data") / base_name

    counter = 1

    while True:
        try:
            experiment_dir.mkdir(parents=True, exist_ok=False)
            break
        except FileExistsError:
            experiment_dir = Path("data") / f"{base_name}_{counter}"
            counter += 1

    (experiment_dir / "raw").mkdir()

    return experiment_dir


def save_json(path: Path, data: dict | list) -> None:
    path.write_text(
        json.dumps(data, ensure_ascii=False, indent=4),
        encoding="utf-8"
    )