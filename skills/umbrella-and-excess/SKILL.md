---
name: umbrella-and-excess
metadata:
  furtherai-display-name: Umbrella and Excess
  furtherai-audience: carrier, mga
description: Umbrella and excess liability reference covering umbrella versus follow-form excess, the schedule of underlying insurance, attachment points and layers, self-insured retention, quota share and lead versus excess layers. Use in a workflow step that reads umbrella or excess submissions, underlying schedules, quotes, towers or policies.
---

# Umbrella and Excess

This skill is written for an insurer (carrier) or MGA that receives umbrella and excess submissions. It explains how umbrella and excess liability sit over other policies and how a tower of layers is written down. The step's prompt says which fields to return, what minimum underlying limits apply and how layers are displayed.

## The concepts

- **Underlying insurance**: the policies an umbrella or excess policy sits over.
- **Umbrella**: adds limits above the scheduled underlying policies and has its own coverage terms. It can cover some losses the underlying policies do not. For those it "drops down" and pays above a **self-insured retention (SIR)**. Many forms use **retained limit** for this amount, but in some forms retained limit also means the applicable underlying limits, so the label alone does not prove an SIR.
- **Follow-form excess**: adds limits above the underlying policies on the terms of the policy it follows, apart from changes its own wording makes.
- **Schedule of underlying insurance**: the list, in the umbrella or excess policy or application, of each underlying policy with its type, insurer, policy number, period and limits.
- **Umbrella or excess limits**: each occurrence and aggregate. Limits printed in the schedule of underlying insurance belong to the underlying policies.
- **Attachment point**: the amount of loss below a layer that must be used up before that layer pays.
- **Layer**: one slice of limit in a tower. "5M xs 5M" (also "5x5", "$5M excess of $5M") is a 5,000,000 limit attaching above 5,000,000. "xs P" or "x Primary" means excess of the primary policies.
- **Lead umbrella or lead excess**: the first layer above primary. Higher layers usually follow its form. **Excess layers** are counted upward from it. Naming varies between documents, so read the position from the attachment point.
- **Quota share**: two or more insurers share one layer, each taking a stated percentage or amount. "5M part of 25M xs 25M" (also "p/o") is a 5,000,000 share of a 25,000,000 layer attaching at 25,000,000.
- **SIR on an umbrella** applies only where no underlying policy responds. It is not a coverage and not the attachment point over scheduled underlying policies.
- **Usual underlying lines**: general liability (each occurrence, general aggregate, products-completed operations aggregate), auto liability (combined single limit or split limits), employers liability (each accident, disease policy limit, disease each employee). Other lines can be scheduled too.
- **Employers liability** is normally Part Two of the workers compensation policy. Take its limits and carrier from the policy that provides it. Where stop gap employers liability comes from another policy or an endorsement (often on the GL policy in a monopolistic state), use that policy or endorsement.

## Where to look

| Place | What it tells you | Traps |
| --- | --- | --- |
| ACORD umbrella/excess section (ACORD 131) | Umbrella or excess, limits requested, retention, underlying policies by line, new or renewal | Underlying entries can describe the coming period or the expiring one. Check the dates. |
| Broker email | The layer requested ("10M xs P", "5M xs 5M"), tower already placed | "1MM" alone does not say whether it is the request or an underlying limit. An attached quote for a lower layer is not the request. |
| Schedule of underlying insurance | Underlying carriers, policy numbers, periods, limits | It can run over several pages. Employee benefits liability can be nested in the GL entry. |
| Tower chart or program summary | Every layer with carrier, limit and attachment | Charts can show last year's tower. Quota share participants share one layer. |
| Loss runs | Recognise as loss history only | Not a source for layers. |

## How to tell things apart

- **Umbrella limits vs underlying limits.** A 1,000,000 / 2,000,000 pair in the underlying schedule is the GL policy's limit.
- **Limit vs attachment point.** In "5M xs 2M", 5M is the limit and 2M is the attachment. A layer's limit is never its own attachment point.
- **SIR vs deductible vs attachment point.** Three different amounts. An underlying policy's deductible or SIR belongs to that policy.
- **The requested layer vs the underlying.** The umbrella or excess being requested is never a row in its own underlying schedule.
- **Underlying umbrella vs expiring umbrella.** An umbrella that stays in force beneath a new excess layer is underlying. One that ends when the new period starts is expiring.
- **Quota share vs layers.** Quota share participants have the same attachment point. Layers have different ones.

## Choices the prompt makes

- **Minimum underlying limits.** Insurers set required minimums by line. Silent prompt: test nothing and return the underlying limits as printed.
- **Layer display**: one row per policy, per layer or per participant; attachment as printed or as a running total. Silent prompt: one row per policy, limit and attachment as printed, ordered from primary upward.
- **Which underlying version to use** when expiring and renewal are both present. Silent prompt: the policy in force during the period being quoted, else the expiring one, labelled as expiring.
- **Requested limit source.** Silent prompt: the broker's stated request, else the application.
- **Attachment when not printed.** Some prompts add the layers beneath. Silent prompt: not stated.

## Do not assume

- Do not add layers together to derive an attachment point unless the step's prompt asks for that calculation. Do not derive a total tower limit by adding layers.
- Do not assume underlying limits of 1,000,000 / 2,000,000 when they are not printed.
- Do not infer a position (lead, second excess) from the size of the limit or the order of pages.
- Do not treat an umbrella as follow form, or an excess as having an SIR, without wording that says so.
- Do not merge two underlying policies of the same line, or drop a second schedule with different policy numbers as a repeat.

## Hard cases

1. The broker writes "Looking for 5x5. Lead is placed." Answer: a 5,000,000 layer attaching at 5,000,000. The lead umbrella is underlying to it.
2. A tower chart shows "Carrier A 10M p/o 25M xs 25M; Carrier B 15M p/o 25M xs 25M". Answer: one 25,000,000 layer attaching at 25,000,000, shared 40 percent and 60 percent.
3. Declarations read "Each Occurrence 5,000,000; Aggregate 5,000,000; Retained Limit 10,000". Answer: umbrella limits of 5,000,000 with a retained limit of 10,000, reported under that label. Call it an SIR only when the policy wording or a schedule entry says so. The attachment over scheduled underlying policies is not 10,000.
4. The GL entry in the underlying schedule ends with "Including Employee Benefits: 1,000,000 each claim / 1,000,000 aggregate". Answer: a separate underlying coverage with the GL carrier, policy number and dates.
