import hashlib
import mimetypes
import os
import shutil
from dataclasses import dataclass
from pathlib import Path
from uuid import uuid4


class StorageError(ValueError):
    pass


@dataclass(frozen=True)
class StoredFile:
    relative_path: str
    sha256: str
    mime_type: str
    size_bytes: int


class MediaStorageService:
    def __init__(self, root: Path) -> None:
        self.root = root.resolve()
        self.temp = self.root / "temp"
        self.media = self.root / "media"
        self.temp.mkdir(parents=True, exist_ok=True)
        self.media.mkdir(parents=True, exist_ok=True)

    def resolve(self, relative_path: str) -> Path:
        candidate = (self.root / relative_path).resolve()
        if candidate != self.root and self.root not in candidate.parents:
            raise StorageError("Caminho fora do armazenamento autorizado")
        return candidate

    def import_file(self, source: Path, allowed_extensions: set[str]) -> StoredFile:
        source = source.resolve(strict=True)
        extension = source.suffix.lower()
        if extension not in allowed_extensions:
            raise StorageError(f"Extensão não permitida: {extension}")
        digest = hashlib.sha256()
        with source.open("rb") as stream:
            for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(chunk)
        name = f"{uuid4().hex}{extension}"
        temporary = self.temp / f"{name}.part"
        target = self.media / name
        shutil.copyfile(source, temporary)
        os.replace(temporary, target)
        mime = mimetypes.guess_type(target.name)[0] or "application/octet-stream"
        return StoredFile(
            relative_path=target.relative_to(self.root).as_posix(),
            sha256=digest.hexdigest(),
            mime_type=mime,
            size_bytes=target.stat().st_size,
        )
