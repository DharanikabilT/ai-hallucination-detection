
import json
import uuid
from datetime import datetime, timezone
from pathlib import Path


def save_answer(question, answer, metadata):
    if not isinstance(metadata, dict):
        raise TypeError("metadata must be a dictionary")

    # Generate a unique request ID
    request_id = str(uuid.uuid4())

    # Create storage directory
    project_root = Path(__file__).resolve().parent.parent
    folder = project_root / "data" / "generated_answers"
    folder.mkdir(parents=True, exist_ok=True)

    # Prepare answer and metadata
    data = {
        "request_id": request_id,
        "question": question,
        "primary_answer": answer,
        "metadata": {
            **metadata,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "status": "success"
        }
    }

    # Create JSON filename
    filename = f"answer_{request_id}.json"
    filepath = folder / filename

    # Store data in JSON file
    with open(filepath, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

    print("\nANSWER STORED SUCCESSFULLY")
    print(f"Request ID: {request_id}")
    print(f"File location: {filepath}")

    return request_id
