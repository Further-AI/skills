"""Decide which packaged skills each environment switches on."""

from pathlib import Path
from typing import Literal

import yaml
from pydantic import RootModel

from scripts.skill_catalog import SkillName

Environment = Literal["us-staging", "us-production", "eu-production", "grange"]


class Availability(RootModel[dict[SkillName, Literal["all"] | list[Environment]]]):
    """Every skill's environments; a skill listed nowhere is uploaded but stays off."""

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
        missing = sorted(set(names) - self.root.keys())
        unknown = sorted(self.root.keys() - set(names))
        if missing or unknown:
            raise ValueError(
                "availability.yaml must list exactly the folders under skills/."
                + (f" Add: {', '.join(missing)}." if missing else "")
                + (f" Remove: {', '.join(unknown)}." if unknown else "")
            )
        return [name for name in names if self.root[name] == "all" or environment in self.root[name]]


def load_availability(path: Path) -> Availability:
    """Read the allow list, rejecting unknown environments and malformed entries."""
    return Availability.model_validate(yaml.safe_load(path.read_text()) or {})
