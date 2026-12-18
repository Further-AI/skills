"""Decide where each packaged skill shows: on for everyone, or offered to Agent steps only."""

from pathlib import Path
from typing import Literal

import yaml
from pydantic import RootModel

from scripts.skill_catalog import SkillName

Environment = Literal["us-staging", "us-production", "eu-production", "grange"]


class Availability(RootModel[dict[SkillName, Literal["all", "agent-step"] | list[Environment]]]):
    """Where each packaged skill shows: on for everyone, offered to Agent steps only, or nowhere."""

    def enabled(self, environment: Environment, names: list[str]) -> list[str]:
        """Return the packaged skills this environment switches on, in catalog order.

        Args:
            environment: GitHub environment being published.
            names: Every packaged skill.

        Returns:
            The subset to send as the environment's allow list.

        Raises:
            ValueError: If the file and the packaged skills name different sets.
        """
        self._require_exactly(names)
        return [
            name
            for name in names
            if self.root[name] == "all" or (self.root[name] != "agent-step" and environment in self.root[name])
        ]

    def agent_step(self, names: list[str]) -> list[str]:
        """Return the packaged skills offered to Agent steps only, in catalog order.

        They are never switched on for everyone, so the two lists never overlap.

        Raises:
            ValueError: If the file and the packaged skills name different sets.
        """
        self._require_exactly(names)
        return [name for name in names if self.root[name] == "agent-step"]

    def _require_exactly(self, names: list[str]) -> None:
        missing = sorted(set(names) - self.root.keys())
        unknown = sorted(self.root.keys() - set(names))
        if missing or unknown:
            raise ValueError(
                "availability.yaml must list exactly the folders under skills/."
                + (f" Add: {', '.join(missing)}." if missing else "")
                + (f" Remove: {', '.join(unknown)}." if unknown else "")
            )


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
    """Read the allow list, rejecting repeated skills, unknown environments and malformed entries."""
    return Availability.model_validate(yaml.load(path.read_text(), Loader=_OneEntryPerSkill) or {})
