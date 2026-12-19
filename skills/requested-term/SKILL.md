---
name: requested-term
metadata:
  furtherai-display-name: Requested Term and Expiring Policy
  furtherai-audience: carrier, mga
description: How to tell the requested policy term from the expiring and prior terms in a commercial insurance submission, and how to read transaction type, expiring carrier, policy numbers, target premium, need-by date, and premium against taxes and fees. Use in a workflow step that extracts policy dates, new business or renewal status, expiring policy details or premium figures.
---

# Requested Term and Expiring Policy

This skill is written for an insurer (carrier) or MGA that receives submissions: the requested term is the one an outside broker is asking the receiving organization to quote. It teaches how to tell the term a broker is asking for from every other term and date in a submission, and how to read the expiring policy and its premium figures. The step's prompt names the fields and settles each choice below.

## The concepts

- **Requested term**: the policy period the broker wants quoted, with a requested effective date (inception, proposed effective, coverage start) and a requested expiration date.
- **Expiring policy**: the policy now in force for the same line, which the requested term would replace. Also called current or incumbent.
- **Transaction type**: new business, renewal or rewrite. A rewrite cancels a policy mid-term and replaces it with a new one.
- **Expiring carrier**: the insurance company that issued the expiring policy. An agency, wholesaler, managing general agent, programme name or claims administrator is not the carrier.
- **Target premium**: the price the broker says the insured wants ("target", "budget", "need to be at").
- **Expiring premium**: what the expiring policy cost.
- **Need-by date**: when the broker wants the quote ("need by", "respond by"). It is not a policy date.
- **Premium versus taxes and fees**: premium is the carrier's charge for coverage. Surplus lines tax, stamping fee, and policy, inspection or broker fees are added on top, so a total that includes them is larger than the premium.

## Where to look

| Place | What it tells you | Traps |
|---|---|---|
| Email subject and body | Requested effective date ("Eff 3/1"), term range, need-by date, target and expiring premium | Renewal subjects often carry last year's date. |
| ACORD 125 Policy Information | Proposed effective and expiration dates, Status of Transaction boxes | Forms are reused from the prior year without updating dates. |
| ACORD 125 Prior Carrier Information | Carrier, policy number, premium and term per prior year, by line | A blank preprinted row is not a policy. |
| Expiring declarations page | Expiring carrier, policy number, term, premium | Its effective date starts the expiring term, not the requested one. |
| Quote, proposal or binder for the coming term | The term and premium offered | A proposal can also list the expiring programme, which is a different term. |

## How to tell things apart

- **Not the requested effective date**: email sent date, dates in older quoted messages, signature date, document or quote date, loss run valuation date, retroactive date, project start date, the expiring policy's effective date.
- **Effective and expiration are a pair.** Prefer both from the same source. When the preferred source states only the effective date, take an explicit expiration date from another source only if that source shows the same requested coverage and the same effective date. Never pair dates from documents that show different effective dates.
- **"Renewal" has two meanings.** A broker says renewal because the insured's policy is expiring. A carrier or managing general agent says renewal only when its own policy is being renewed, so an account moving from another carrier is new business to it.
- **Expiring carrier.** The expiring carrier is the issuer named on the expiring policy for the requested line. Being the addressee of the submission, appearing on an old loss run, or writing another line (the underlying GL carrier on an umbrella submission) does not make a carrier the expiring carrier. On a renewal sent to the incumbent, the addressee is the expiring carrier because the expiring policy names it.
- **Policy number.** Carriers commonly build numbers from a letter prefix, a numeric stem and a term suffix (such as "-00", "-01" or a two-digit year) that advances at each renewal. Copy the whole number as printed. A number labelled "Renewal of" or "Replaces" belongs to the prior term. "TBD", a quote number, a claim number and a broker file reference are not policy numbers. A line written inside a package policy carries the package number.
- **Premium figures.** Deposit premium, minimum earned premium and one line's share of a package each differ from the annual policy premium. A quoted premium is neither a target nor an expiring premium. Premiums from two carriers quoting the same line are alternatives and are never added.
- **Date shorthand.** "11/09/2026-2027" means 11/09/2026 to 11/09/2027. London market paper writes the day first.

## Choices the prompt makes

1. **What counts as a renewal.** Renewal of the recipient's own policy only, or whatever the broker or form says. Fallback: report the transaction type the current submission states and name the expiring carrier.
2. **Which source wins for dates.** Broker email first, or application first. Fallback: the latest explicit statement in the current email, then the current application, then a quote or binder for the coming term.
3. **Inferring the expiration date.** Effective date plus one year, or never. Fallback: do not calculate.
4. **Renewal with no stated effective date.** Fallback: use the expiring policy's expiration date only when the request is plainly to renew that policy, and say it was derived.
5. **Dates without a year.** Fallback: the next occurrence on or after the email's sent date, marked as inferred.
6. **"ASAP".** Fallback: treat it as urgency, not a date, and use an explicit date from the same submission when one exists.
7. **No target premium stated.** Some let the expiring premium stand in. Fallback: keep them separate.
8. **Premium with or without taxes and fees.** Fallback: premium before taxes and fees.

## Do not assume

- Do not assume a twelve-month term.
- Do not derive a rate from premium and exposure, or a premium from a rate.
- Do not combine a carrier, premium and term from different documents into one policy.

## Hard cases

1. Subject says "Renewal eff 4/1/2026". The ACORD 125 shows 4/1/2025 to 4/1/2026 and was signed in March 2026. The form was reused. Under the fallback the effective date is 4/1/2026 and the expiration is not stated.
2. "Incumbent is renewing at $48,000, we need to be at $40,000." Target premium is $40,000. The $48,000 is a renewal quote, not the expiring premium.
3. Declarations show "Total Premium $58,397.00" and "Total Due $60,504.02" with surplus lines tax and stamping fee between them. The premium is $58,397.00.
4. Policy number ABC1234567-03 with "Renewal of ABC1234567-02" beneath it. The expiring policy number is ABC1234567-03.
5. "Need a quote by Friday for a 6/15 effective date." Friday is the need-by date. 6/15 is the effective date, with the year settled by choice 5.
