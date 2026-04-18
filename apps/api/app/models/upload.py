from dataclasses import dataclass


@dataclass(slots=True)
class StoredUpload:
    id: str
    filename: str
    storage_path: str
    public_url: str
    content_type: str
