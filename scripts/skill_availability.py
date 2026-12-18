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


def load_availability(path: Path) -> Availability:
    """Read the allow list, rejecting unknown environments and malformed entries."""
    return Availability.model_validate(yaml.safe_load(path.read_text()) or {})
