# FurtherAI Skills

This repository stores, validates, and packages skills for FurtherAI agents. A
skill is a folder of instructions and optional supporting files that an agent
uses to perform a task.

## Available skills

| Skill | Purpose |
| --- | --- |
| [Broker and Underwriter](skills/broker-and-underwriter/SKILL.md) | Agent step only. **Covers:** who the retail agent, wholesale broker, producer, agency, MGA and underwriter are, where each is printed, and how to read their contact details. **For:** carriers and MGAs. It also says how the terms read for a wholesale broker, retail agency or reinsurer, but was not written from their workflows. **Pin it when:** a step extracts or checks broker, agency, producer or underwriter fields from submission emails, ACORD forms or applications. |
| [Commercial Auto Check](skills/commercial-auto-check/SKILL.md) | Decode fleet VINs with NHTSA and review a motor carrier's FMCSA registration and safety record. |
| [Date of Loss Weather Check](skills/date-of-loss-weather-check/SKILL.md) | Check NOAA storm records for hail, wind, tornado, flood, or lightning near a claimed loss. |
| [Distance to Coast](skills/distance-to-coast/SKILL.md) | Give a ZIP code's distance to the coast and Great Lakes with the standard distance band. |
| [Document Design](skills/document-design/SKILL.md) | Apply the house visual style (fonts, colors, layouts, footer) to new Word, PowerPoint, Excel, and PDF files. |
| [FDA Recall History](skills/fda-recall-history/SKILL.md) | Look up a company's FDA food, drug, and device recall history since 2012. |
| [Fill Forms](skills/fill-forms/SKILL.md) | Fill existing PDF, DOCX and XLSX forms from sources using native verification and explicit blank disclosures. |
| [Flood Claim History](skills/flood-claim-history/SKILL.md) | Summarize NFIP flood claims for a ZIP code or county since 1978. |
| [Healthcare Exclusion Screen](skills/healthcare-exclusion-screen/SKILL.md) | Screen people and businesses against the HHS-OIG exclusion list (LEIE). |
| [Industry Code Extraction](skills/industry-code-extraction/SKILL.md) | Identify a business's NAICS and SIC codes. |
| [Industry Hazard Benchmark](skills/industry-hazard-benchmark/SKILL.md) | Benchmark an industry's BLS injury and fatality rates by NAICS code. |
| [Location Hazard History](skills/location-hazard-history/SKILL.md) | Summarize a location's severe weather and FEMA disaster history, ranked against every U.S. county. |
| [Medical Code Lookup](skills/medical-code-lookup/SKILL.md) | Explain ICD-10-CM and HCPCS Level II codes and check them against the reported injury. |
| [Mine Safety Record](skills/mine-safety-record/SKILL.md) | Look up a mine's MSHA registration and safety record since 2021. |
| [Payroll Reasonableness](skills/payroll-reasonableness/SKILL.md) | Check reported payroll against BLS wages by occupation, industry, and state. |
| [Wildfire Risk](skills/wildfire-risk/SKILL.md) | Rate wildfire exposure for a community, ZIP code, or county from USDA Forest Service data. |

## Backlog

`skills-backlog/` holds skills that are kept in the repository but not published.
Only folders under `skills/` are packaged and released. Move a folder between
the two directories to publish or retire it.

| Skill | Purpose |
| --- | --- |
| [Spreadsheet](skills-backlog/excel-generation/SKILL.md) | Build and check Excel workbooks from insurance documents and spreadsheets. |
| [Documents](skills-backlog/docx/SKILL.md) | Edit and inspect `.docx` documents with the `paper-docx` distribution. |
| [Presentation](skills-backlog/pptx/SKILL.md) | Edit and inspect `.pptx` decks with the `paper-pptx` distribution. |

The `docx` and `pptx` skills are vendored from
[paper-instruments/skills](https://github.com/paper-instruments/skills) (MIT —
each skill directory carries its LICENSE) and assume the matching `paper-*`
distributions are installed in the agent's environment. They document
`paper-docx==0.2.0` and `paper-pptx==0.2.0`, and install them only from the
hash-locked `requirements.txt` in each skill directory. Regenerate a lockfile with
the command in its header when changing the pinned release.

## Product names

Keep `name` equal to the skill folder and use optional metadata for its UI label:

```yaml
name: pptx
metadata:
  furtherai-display-name: Presentation
```

The label changes how the skill appears in FurtherAI. Identifiers, permissions,
and saved selections still use `name`. Skills without a label keep their current
sentence-case name. Publishing preserves this metadata inside the skill bundle.

## Who a skill is for

A skill written for workflow steps says which kinds of organization it was written
for, so a builder can tell whether it fits the customer:

```yaml
metadata:
  furtherai-audience: carrier, mga
```

The value is a comma-separated list from `carrier`, `mga`, `wholesale-broker`,
`retail-agency` and `reinsurer`. Insurance terms shift with where an organization
sits between the insured and the insurer, so list only the kinds the skill's
content was written and checked for. Nothing in the product reads this field yet;
it travels inside the published bundle and is for people choosing a skill.

## Getting started

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), then run
from the repository root:

```sh
uv sync --locked
uv run python scripts/skill_bundle.py skills/wildfire-risk --output dist/wildfire-risk.zip
```

This validates the skill and writes `dist/wildfire-risk.zip`. Omit
`--output` and its path to validate without creating a ZIP. The `dist/` directory
is gitignored.

The ZIP contains `SKILL.md` at its root and preserves resource paths, file contents,
and executable flags. Unchanged inputs produce identical ZIPs.

## Automatic publication

Merging to `main` publishes every skill to every environment in the table under
[Configure publishing](#configure-publishing) after tests, type checks, and bundle
validation pass. Each environment uploads the complete catalog and activates it
atomically. Evaluation scores do not block merges or publication. The publishing
jobs run independently; a failure in one does not cancel the others.

The catalog contains every folder under `skills/` (see the table above).
[`availability.yaml`](availability.yaml) says where each one shows; see
[Where a skill shows](#where-a-skill-shows). Removing a folder, or moving it to
`skills-backlog/`, retires that skill from future use; historical bundles remain
stored.
Failed uploads, stale commits, and catalog conflicts leave that environment's
active catalog unchanged.

Logfire's `flag_enable_furtherai_skills` remains the global off switch.
With backend support for catalog defaults deployed, published skills turn on
automatically for organizations and members with no saved setting. Explicit admin
disables and personal opt-outs remain in effect. UAA includes enabled skills in
its automatic roster; other agent surfaces keep their own selection rules.

Download each environment's `skill-bundles` artifact from
[Actions](https://github.com/Further-AI/skills/actions/workflows/validate.yml).
To package the complete catalog locally:

```sh
uv run python -m scripts.skill_catalog skills --output dist/release
```

## Where a skill shows

Every folder under `skills/` needs one line in
[`availability.yaml`](availability.yaml) listing the surfaces it is on:

| Surface | What it covers |
| --- | --- |
| `chat-and-library` | Every chat (home chat, Slack and Teams, run chat, Builder chat) and the skill library with its on/off switches. |
| `agent-step` | Agent steps, Exposures steps and agents built on them. |

| Value | Meaning |
| --- | --- |
| `[chat-and-library, agent-step]` | On both, for every organization. |
| `[agent-step]` | Offered to Agent and Exposures steps only. A step must pin it; it never loads by itself, and it never shows in chat or the library. Only organizations with the backend's `flag_enable_agent_step_listed_skills` on see it. |
| `[]` | Packaged and uploaded, but on nowhere. |

A skill wanted on both lists both. `[chat-and-library]` alone is not supported.

The publisher sends one list per surface with each release. It also still sends
`enabled_skills`, the older single list, as the skills on both surfaces: the
backend no longer reads it, and keeps it only so an older backend can read the
catalog after a rollback.

Tests fail when a folder has no line, a line has no folder, a skill is listed
twice, or a surface is misspelled, and the publisher stops before uploading
anything in the same cases.

## Configure publishing

Every backend must support `GET/PUT /api/v1/internal/skills/catalog`, including
`enabled_skills`, and have their FurtherAI ownership and Azure storage settings
configured.

Create these GitHub environments, restricted to `main`, and set `SKILLS_API_URL`
in each to its backend's HTTPS base URL without `/api/v1`:

| GitHub environment | Destination | Backend `SKILLS_PUBLISH_AUDIENCE` |
| --- | --- | --- |
| `us-staging` | US staging backend | `furtherai-skills-us-staging` |
| `us-production` | US production backend | `furtherai-skills-production` |
| `eu-production` | EU production backend | `furtherai-skills-eu-production` |
| `grange` | Grange single-tenant backend | `furtherai-skills-grange` |

Each backend keeps its own catalog, so an environment missing from this table and
from the workflow matrix shows no FurtherAI skills. Add every new FurtherAI
environment to both.

Set the repository variable `SKILLS_PUBLISH_ENABLED` to `true`. The publisher uses
GitHub OIDC; no GitHub App, Braintrust key, Azure credential, or long-lived
publishing token is required in this repository for publication.

Run **Validate and publish** manually on the current `main` commit to verify every
environment. Later merges publish automatically. Missing configuration fails
the affected job. A catalog conflict stops publication; inspect the competing
release before rerunning the current `main` commit.

## Evaluation

Run quality comparisons separately using the backend evaluation suite. This
repository does not trigger evaluations or require their results to publish.
Only `validate` is a required branch check.

## Adding a skill

Each skill follows the [Agent Skills format](https://agentskills.io/specification):
create `skills/<name>/SKILL.md` with YAML `name` and `description` between `---`
delimiters, followed by the instructions. The name must match the folder.
Use an existing skill as an example.
Add the skill's line to [`availability.yaml`](availability.yaml); see
[Where a skill shows](#where-a-skill-shows).

Optional `scripts/`, `references/`, `assets/`, and other resource files are included
recursively. The skill's root `tests/` and all `__pycache__/` directories are
excluded. Run the same
packaging command with your skill's path; CI discovers it automatically.

Packaging rejects symlinks, special files, and unsafe paths. Limits per skill:

| Item | Maximum |
| --- | --- |
| Individual file | 10 MiB |
| Total file contents and final ZIP (each) | 30 MiB |
| Included files | 1,024 |
| YAML frontmatter | 64 KiB |
| Name / description / compatibility | 64 / 1,024 / 500 characters |

File restrictions, size caps, and file-count limits match FurtherAI's backend
([bundle validation](https://github.com/Further-AI/fai-automation-backend/blob/769a1f66a1cd87ddef9cbb7020ed79462d0966ce/src/backend/skills/storage.py),
[frontmatter validation](https://github.com/Further-AI/fai-automation-backend/blob/769a1f66a1cd87ddef9cbb7020ed79462d0966ce/src/backend/skills/manifest.py)).
Metadata field lengths follow the [Agent Skills specification](https://agentskills.io/specification#frontmatter).

### Narrate each phase

Keep user-visible progress lines short and place them immediately before the work
they describe. The chat shows them in its normal status line and step list; the
summary card reads only the fenced `fai-form-summary` block, never the step
commands, so commands may be prefixed or reworded without breaking it.

`fill_plan.py` emits that block after a successful verified fill whenever
`FAI_FORM_SUMMARY_CARDS=1`. The backend sets it on e2b turns that render cards;
agent-factory turns instead carry the line `Form summary cards: available.` in
their turn context, and the skill then sets the variable on its helper command.
Explicit summary options remain available for local use and tests.

Fill plans may add an optional human-facing `label` to every entry in `fields`
and `blanks`, for example `{"id":"tax_id","label":"FEIN",...}`. Summary cards
prefer this label to inspection metadata, while native filling continues to use
the inspected `id`.

## Development

Bundle validation lives in [scripts/skill_bundle.py](scripts/skill_bundle.py), complete
packaging in [scripts/skill_catalog.py](scripts/skill_catalog.py), and publishing
lives in [scripts/publish_skill.py](scripts/publish_skill.py). Tests are in `tests/`.

```sh
uv run pytest -x --tb=short
uv run ty check scripts tests skills-backlog/excel-generation/scripts
```
