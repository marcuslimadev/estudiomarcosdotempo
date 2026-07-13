from pathlib import Path

from app.services.seed import load_yaml

ROOT = Path("projects/a_palavra_proibida")


def test_canonical_characters() -> None:
    characters = load_yaml(ROOT / "bible" / "characters.yaml")["characters"]
    by_id = {item["id"]: item for item in characters}
    assert by_id["cecilia"]["canonical_age"] == 9
    assert by_id["cecilia"]["appearance"]["hair"] == "long_dark_curly"
    assert by_id["cristine"]["canonical_age"] == 37


def test_episode_has_six_shots() -> None:
    episode = load_yaml(ROOT / "episodes" / "ep01" / "episode.yaml")
    assert episode["title"] == "O Trabalho Fácil"
    assert len(episode["shots"]) == 6
