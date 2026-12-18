"""Decide which surfaces each packaged skill is on."""

from pathlib import Path
from typing import Literal, get_args

import yaml
from pydantic import RootModel, model_validator

from scripts.skill_catalog import SkillName

Surface = Literal["chat-and-library", "agent-step"]


class Availability(RootModel[dict[SkillName, list[Surface]]]):
    """The surfaces each packaged skill is on; an empty list packages a skill without switching it on."""

    @model_validator(mode="after")
    def on_every_surface_or_none(self) -> "Availability":
        """Refuse a skill on one surface only until the backend keeps a list per surface."""
        partial = sorted(
            name
            for name, surfaces in self.root.items()
            if surfaces and (len(surfaces) != len(set(surfaces)) or set(surfaces) != set(get_args(Surface)))
        )
        if partial:
            raise ValueError(
                f"List every surface ({', '.join(get_args(Surface))}) once, or none, for: {', '.join(partial)}. "
                "A skill on one surface only is not supported yet."
            )
        return self

    def enabled(self, names: list[str]) -> list[str]:
        """Return the packaged skills that are switched on, in catalog order.

        Args:
            names: Every packaged skill.

        Returns:
            The subset to send as the catalog's enabled list.

        Raises:
            ValueError: If the file and the packaged skills name different sets.
        """
        missing = sorted(set(names) - self.root.keys())
        unknown = sorted(self.root.keys() - set(names))
        if missing or unknown:
            raise ValueError(
                "availability.yaml must list exactly the folders under skills/."
                + (f" Add: {', '.join(missing)}." if missing else "")
                + (f" Remove: {', '.join(unknown)}." if unknown else "")
            )
        return [name for name in names if self.root[name]]

    def on(self, surface: Surface, names: list[str]) -> list[str]:
        """Return the packaged skills that list one surface, in catalog order."""
        return [name for name in self.enabled(names) if surface in self.root[name]]


class _OneEntryPerSkill(yaml.SafeLoader):
    """Safe YAML that refuses a repeated key, which plain loading would resolve to the last entry."""


def _mapping_without_repeats(loader: _OneEntryPerSkill, node: yaml.MappingNode) -> dict[object, object]:
    keys = [loader.construct_object(key) for key, _ in node.value]
    repeated = sorted({str(key) for key in keys if keys.count(key) > 1})
    if repeated:
        raise ValueError(f"availability.yaml lists a skill more than once: {', '.join(repeated)}.")
    return loader.construct_mapping(node)


_OneEntryPerSkill.add_constructor(yaml.SafeLoader.DEFAULT_MAPPING_TAG, _mapping_without_repeats)


def load_availability(path: Path) -> Availability:
    """Read the file, rejecting repeated skills, unknown surfaces and malformed entries."""
    return Availability.model_validate(yaml.load(path.read_text(), Loader=_OneEntryPerSkill) or {})
