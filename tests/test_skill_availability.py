"""Check the availability file against the repository and the rules for what a skill may list."""

from pathlib import Path

import pytest
import yaml
from pydantic import ValidationError

from scripts.skill_availability import Availability, load_availability

ROOT = Path(__file__).parents[1]
BOTH = ["chat-and-library", "agent-step"]


def test_every_skill_already_published_stays_on() -> None:
    """Adding the file must not take a live skill away: the publisher used to switch on every folder."""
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

    enabled = load_availability(ROOT / "availability.yaml").enabled(names)

    assert set(live) <= set(enabled)
    assert enabled == names


def test_a_skill_with_no_surfaces_is_packaged_but_not_switched_on() -> None:
    availability = Availability.model_validate({"live": BOTH, "parked": []})

    assert availability.enabled(["live", "parked"]) == ["live"]
    assert availability.on("chat-and-library", ["live", "parked"]) == ["live"]


@pytest.mark.parametrize(
    "surfaces",
    [
        ["chat-and-library"],
        ["agent-step"],
        ["chat-and-library", "chat-and-library"],
        ["chat-and-library", "agent-step", "agent-step"],
    ],
    ids=["chat_and_library_only", "agent_step_only", "one_surface_twice", "a_surface_repeated"],
)
def test_a_skill_on_one_surface_only_is_refused_for_now(surfaces: list[str]) -> None:
    with pytest.raises(ValidationError, match="for: partial"):
        Availability.model_validate({"live": BOTH, "partial": surfaces})


@pytest.mark.parametrize(
    ("entries", "names", "message"),
    [
        ({"listed": BOTH}, ["listed", "new-folder"], "Add: new-folder"),
        ({"listed": BOTH, "deleted-folder": BOTH}, ["listed"], "Remove: deleted-folder"),
    ],
)
def test_file_and_folders_must_agree(entries: dict[str, list[str]], names: list[str], message: str) -> None:
    with pytest.raises(ValueError, match=message):
        Availability.model_validate(entries).enabled(names)


@pytest.mark.parametrize("value", ["all", ["builder"], True, None])
def test_anything_but_a_list_of_known_surfaces_is_rejected(tmp_path: Path, value: object) -> None:
    path = tmp_path / "availability.yaml"
    path.write_text(yaml.safe_dump({"a-skill": value}))

    with pytest.raises(ValidationError):
        load_availability(path)


def test_a_skill_listed_twice_is_rejected_instead_of_taking_the_last_entry(tmp_path: Path) -> None:
    path = tmp_path / "availability.yaml"
    path.write_text("docx: []\npdf: [chat-and-library, agent-step]\ndocx: [chat-and-library, agent-step]\n")

    with pytest.raises(ValueError, match="more than once: docx"):
        load_availability(path)
