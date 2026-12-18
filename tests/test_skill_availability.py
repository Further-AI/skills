"""Check the allow list file against the repository and the publish workflow."""

from pathlib import Path
from typing import get_args

import pytest
import yaml
from pydantic import ValidationError

from scripts.skill_availability import Availability, Environment, load_availability

ROOT = Path(__file__).parents[1]


def test_repository_file_lists_exactly_the_published_folders() -> None:
    names = sorted(path.name for path in (ROOT / "skills").iterdir())
    availability = load_availability(ROOT / "availability.yaml")
    for environment in get_args(Environment):
        assert set(availability.enabled(environment, names)) <= set(names)


def test_every_skill_already_published_stays_on_for_everyone() -> None:
    """Adding the allow list must not take a live skill away from any environment."""
    live = [
        "commercial-auto-check",
        "date-of-loss-weather-check",
        "distance-to-coast",
        "document-design",
        "fda-recall-history",
        "fill-forms",
        "flood-claim-history",
        "healthcare-exclusion-screen",
        "industry-code-extraction",
        "industry-hazard-benchmark",
        "location-hazard-history",
        "medical-code-lookup",
        "mine-safety-record",
        "payroll-reasonableness",
        "wildfire-risk",
    ]
    names = sorted(path.name for path in (ROOT / "skills").iterdir())
    availability = load_availability(ROOT / "availability.yaml")
    for environment in get_args(Environment):
        assert set(live) <= set(availability.enabled(environment, names))
    assert not set(live) & set(availability.agent_step(names))


def test_agent_step_skill_is_offered_to_agent_steps_and_on_for_no_one() -> None:
    availability = Availability.model_validate({"everywhere": "all", "for-steps": "agent-step", "parked": []})
    names = ["everywhere", "for-steps", "parked"]
    for environment in get_args(Environment):
        assert availability.enabled(environment, names) == ["everywhere"]
    assert availability.agent_step(names) == ["for-steps"]


def test_environments_match_the_publish_matrix() -> None:
    workflow = yaml.safe_load((ROOT / ".github/workflows/validate.yml").read_text())
    matrix = workflow["jobs"]["publish"]["strategy"]["matrix"]["include"]
    assert {entry["environment"] for entry in matrix} == set(get_args(Environment))


def test_skill_is_on_only_where_listed() -> None:
    availability = Availability.model_validate({"everywhere": "all", "trial": ["us-staging"], "parked": []})
    names = ["everywhere", "parked", "trial"]
    assert availability.enabled("us-staging", names) == ["everywhere", "trial"]
    assert availability.enabled("us-production", names) == ["everywhere"]


@pytest.mark.parametrize(
    ("entries", "names", "message"),
    [
        ({"listed": "all"}, ["listed", "new-folder"], "Add: new-folder"),
        (
            {"listed": "all", "deleted-folder": "all"},
            ["listed"],
            "Remove: deleted-folder",
        ),
    ],
)
def test_file_and_folders_must_agree(entries: dict[str, str], names: list[str], message: str) -> None:
    with pytest.raises(ValueError, match=message):
        Availability.model_validate(entries).enabled("us-staging", names)


@pytest.mark.parametrize("value", ["staging", ["us-stagng"], True])
def test_unknown_environment_is_rejected(tmp_path: Path, value: object) -> None:
    path = tmp_path / "availability.yaml"
    path.write_text(yaml.safe_dump({"a-skill": value}))
    with pytest.raises(ValidationError):
        load_availability(path)


def test_a_skill_listed_twice_is_rejected_instead_of_taking_the_last_entry(tmp_path: Path) -> None:
    path = tmp_path / "availability.yaml"
    path.write_text("docx: agent-step\npdf: all\ndocx: all\n")

    with pytest.raises(ValueError, match="more than once: docx"):
        load_availability(path)
