from pathlib import Path

import pytest

from app.services.storage import MediaStorageService, StorageError


def test_blocks_path_traversal(tmp_path: Path) -> None:
    storage = MediaStorageService(tmp_path / "storage")
    with pytest.raises(StorageError):
        storage.resolve("../../secret.txt")


def test_import_hashes_and_uses_internal_name(tmp_path: Path) -> None:
    source = tmp_path / "arquivo com acento á.txt"
    source.write_text("conteúdo", encoding="utf-8")
    storage = MediaStorageService(tmp_path / "storage")
    result = storage.import_file(source, {".txt"})
    assert result.sha256 == "0263637886787eeaa9529fecbc8e63beda6bad2ef5e61c349ff719aad84075b8"
    assert storage.resolve(result.relative_path).read_text(encoding="utf-8") == "conteúdo"
    assert source.name not in result.relative_path
