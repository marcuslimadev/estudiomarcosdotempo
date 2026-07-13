from pathlib import Path
from typing import Any

import yaml
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import Character, Episode, Location, Project, Shot, Wardrobe


def load_yaml(path: Path) -> dict[str, Any]:
    with path.open(encoding="utf-8") as stream:
        data = yaml.safe_load(stream)
    if not isinstance(data, dict):
        raise ValueError(f"YAML inválido: {path}")
    return data


async def seed_project(session: AsyncSession, root: Path) -> dict[str, int]:
    project_data = load_yaml(root / "project.yaml")
    characters_data = load_yaml(root / "bible" / "characters.yaml")["characters"]
    locations_data = load_yaml(root / "bible" / "locations.yaml")["locations"]
    episode_data = load_yaml(root / "episodes" / "ep01" / "episode.yaml")
    counts = {"projects": 0, "characters": 0, "locations": 0, "shots": 0}

    if await session.get(Project, project_data["id"]) is None:
        session.add(Project(**project_data))
        counts["projects"] += 1
    for data in characters_data:
        wardrobe = data.pop("wardrobe")
        if await session.get(Character, data["id"]) is None:
            session.add(Character(project_id=project_data["id"], **data))
            await session.flush()
            session.add(Wardrobe(character_id=data["id"], **wardrobe))
            counts["characters"] += 1
    for data in locations_data:
        if await session.get(Location, data["id"]) is None:
            session.add(Location(project_id=project_data["id"], **data))
            counts["locations"] += 1
    if await session.get(Episode, episode_data["id"]) is None:
        shots = episode_data.pop("shots")
        session.add(Episode(project_id=project_data["id"], **episode_data))
        await session.flush()
        for shot in shots:
            session.add(Shot(episode_id=episode_data["id"], **shot))
            counts["shots"] += 1
    await session.commit()
    return counts
