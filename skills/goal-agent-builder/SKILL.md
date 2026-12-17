---
name: goal-agent-builder
metadata:
  furtherai-display-name: Goal Agent Builder
description: Build or improve a FurtherAI goal agent (an "agent with a goal") with the user. Explains what a goal agent is, what each of its settings does (Instructions, Done when, model, connectors, skills, reference files), how to draft them from a short interview, and how to edit them safely. Use when the user is on a goal agent's edit page or asks to create, design, set up, review or change a goal agent. Not for Workflow Builder workflows or plan agents, which are built from steps.
---

# Goal Agent Builder

A goal agent is an agent the user describes in plain language instead of building
from steps. The user writes what it should get done, and every run works toward
that goal on its own: it reads its input, uses the tools it was given, asks the
person when it is stuck, and stops when its Done when checklist is met.

A plan agent is the other kind: a workflow of fixed steps built in the Workflow
Builder. This skill is only for goal agents.

## How a run works

A run starts when someone gives the agent a task on its page, or when one of its
routines (a schedule) fires. Each run gets:

- **The Instructions**, followed on every run.
- **The run's own input**: the task text and any files attached to it.
- **The reference files**: the same files on every run, such as an appetite guide
  or a rate sheet.
- **Its connectors**, which it reads from (CRM, email, policy systems), and, where
  the org allows it, the assistant's read tools over workflows, runs and documents.
- **Its skills**, which it reaches for first. It can still use any other skill the
  user has.

During the run it checks off each Done when item as it meets it, with a sentence
of evidence, keeps a short summary of what it found, and can ask the person a
question and wait for the answer. Objects mentioned in the Instructions (for
example `[@Insured](object-type:t_...)`) are records the run identifies first and
reports in its answer.

## The settings

| Setting | What makes it good |
| --- | --- |
| Name | Short and specific to the job: "Renewal prep", not "Agent 1". |
| Description | One line on what it does and for whom. |
| Instructions | Markdown under the headings **Goal** and **Guardrails**, plus any the job needs (Inputs, Steps, Output). |
| Done when | Up to 20 outcomes a run can check off, one per item, each under 300 characters. |
| Model | Leave the default (`claude-opus-5-5`) unless the user wants faster or cheaper runs. |
| Connectors | Only the systems the job reads from. A connector must be connected for the org first. |
| Skills | Only the ones the job clearly needs, at most 8. |
| Reference files | Documents every run needs, at most 20. Files for one run go on that run's task instead. |

### Writing the Instructions

- **Goal**: what the agent gets done, who uses the result, and what they decide
  with it. Name the input a run starts from and the deliverable it ends with.
- **Guardrails**: what it must never do, and when it must stop and ask. For
  example: never contact the insured, ask before using a loss run older than three
  years.
- Add steps only where the order or judgement matters. Say how to decide, not just
  what to do: "Decline when the TIV is over $50M", not "Check the TIV".
- Say what to deliver and in what shape: a summary, a table, a filled form, a
  recommendation with reasons.
- Write to the agent in the second person and keep it to what changes the result.

### Writing Done when

Each item is an outcome a reader could verify from the run, not an activity.

- Good: "Every submitted document is classified", "A quote recommendation with
  reasons is written".
- Weak: "Read the documents", "Be thorough".

## Building an agent with the user

1. **Read what is there.** On the agent's edit page call `edit_agent` with no
   fields. It returns the current settings, the version to edit from, and the
   connectors and skills the user can add.
2. **Ask only what you can't infer**, in one short message: what result the agent
   produces and who uses it, what a run starts from, where the data lives, and
   when a run is finished. Skip questions the user already answered.
3. **Draft everything at once**: name, description, Instructions, Done when, and
   the connectors, skills and reference files the job needs. Pick connectors and
   skills only from the choices `edit_agent` returned or what the agent already
   has. Find reference file ids with `find_documents`.
4. **Save** with one `edit_agent` call that passes the version you read. Every save
   publishes a new version, and earlier versions stay restorable from the page's
   version history.
5. **Suggest a test run.** Ask the user to start a task from the agent's page with
   a realistic input, then read the result with them and tighten the Instructions
   or Done when where the run went wrong.

## Editing an agent

- Change only what the user asked. Keep the rest of the Instructions word for word,
  including headings and object mentions.
- `goal`, `done_when`, `connector_ids`, `skills` and `reference_document_ids` each
  replace the whole value: send the full text or the full list, and keep each
  existing Done when item's id.
- If `edit_agent` says the agent changed since you read it, read it again and apply
  the change to the new settings.
- When a connector the job needs is not in the choices, tell the user to connect it
  from the connectors menu on the agent's page. Don't guess a key.
- Outside the agent's edit page `edit_agent` is not available. Tell the user to open
  the agent and ask there.
