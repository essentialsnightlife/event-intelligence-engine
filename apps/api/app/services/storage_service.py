from __future__ import annotations

from pathlib import Path
from uuid import uuid4

from fastapi import UploadFile

from app.config import Settings
from app.models.upload import StoredUpload


class StorageService:
    def __init__(self, settings: Settings):
        self.settings = settings

    async def save_upload(self, file: UploadFile) -> StoredUpload:
        extension = Path(file.filename or "upload.bin").suffix or ".bin"
        upload_id = str(uuid4())
        filename = f"{upload_id}{extension}"
        storage_dir = Path(self.settings.local_storage_path)
        storage_dir.mkdir(parents=True, exist_ok=True)
        destination = storage_dir / filename
        contents = await file.read()
        destination.write_bytes(contents)
        await file.seek(0)
        return StoredUpload(
            id=upload_id,
            filename=file.filename or filename,
            storage_path=str(destination),
            public_url=f"/local-storage/{filename}",
            content_type=file.content_type or "application/octet-stream",
        )
