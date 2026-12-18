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
    def supported_surfaces(self) -> "Availability":
        """Refuse a repeated surface, and a skill for chat and the library that Agent steps would not get."""
        repeated = sorted(name for name, surfaces in self.root.items() if len(surfaces) != len(set(surfaces)))
        if repeated:
            raise ValueError(f"List each surface once for: {', '.join(repeated)}.")
        chat_only = sorted(name for name, surfaces in self.root.items() if surfaces == ["chat-and-library"])
        if chat_only:
            raise ValueError(
                f"A skill for chat and the library only is not supported; add agent-step for: {', '.join(chat_only)}."
            )
        return self

    def on(self, surface: Surface, names: list[str]) -> list[str]:
        """Return the packaged skills that list one surface, in catalog order.

        Args:
            surface: The surface whose list to build.
            names: Every packaged skill.

        Returns:
            The skills to send as that surface's list.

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
        return [name for name in names if surface in self.root[name]]

    def on_both(self, names: list[str]) -> list[str]:
        """Return the skills on every surface: what a backend from before surface lists switches on."""
        return [name for name in self.on(get_args(Surface)[0], names) if len(self.root[name]) == len(get_args(Surface))]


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
