"""Check the availability file against the repository and the rules for what a skill may list."""

from pathlib import Path

import pytest
import yaml
from pydantic import ValidationError

from scripts.skill_availability import Availability, load_availability

ROOT = Path(__file__).parents[1]
BOTH = ["chat-and-library", "agent-step"]


def test_every_skill_already_published_stays_on() -> None:
    """A live skill must not leave a surface by accident: the publisher used to switch on every folder.

    To take one off a surface on purpose, remove its name from this list in the same change.
    Deleting or moving a skill's folder needs no edit here.
    """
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

    still_packaged = set(live) & set(names)
    for surface in ("chat-and-library", "agent-step"):
        assert still_packaged <= set(availability.on(surface, names))
    assert still_packaged <= set(availability.on_both(names))


def test_a_skill_with_no_surfaces_is_packaged_but_not_switched_on() -> None:
    availability = Availability.model_validate({"live": BOTH, "parked": []})

    for surface in ("chat-and-library", "agent-step"):
        assert availability.on(surface, ["live", "parked"]) == ["live"]
    assert availability.on_both(["live", "parked"]) == ["live"]


def test_a_skill_for_agent_steps_only_is_left_off_chat_and_the_library() -> None:
    names = ["live", "for-steps"]
    availability = Availability.model_validate({"live": BOTH, "for-steps": ["agent-step"]})

    assert availability.on("agent-step", names) == names
    assert availability.on("chat-and-library", names) == ["live"]
    assert availability.on_both(names) == ["live"]


@pytest.mark.parametrize(
    "surfaces",
    [
        ["chat-and-library"],
        ["agent-step", "agent-step"],
        ["chat-and-library", "agent-step", "agent-step"],
    ],
    ids=["chat_and_library_only", "one_surface_twice", "a_surface_repeated"],
)
def test_a_skill_for_chat_only_or_with_a_repeated_surface_is_refused(surfaces: list[str]) -> None:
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
        Availability.model_validate(entries).on("agent-step", names)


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
