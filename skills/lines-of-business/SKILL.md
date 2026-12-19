---
name: lines-of-business
metadata:
  furtherai-display-name: Lines of Business Requested
  furtherai-audience: carrier, mga
description: The standard commercial insurance lines, their short names, and how to tell a line being requested or quoted from one only mentioned, listed as existing coverage, or endorsed onto another policy. Use in a workflow step that decides which lines a submission requests or a quote or policy packet contains.
---

# Lines of Business Requested

This skill is written for an insurer (carrier) or MGA that receives submissions, where a requested line is one an outside broker is asking the receiving organization to quote. It teaches the standard commercial lines and how to decide whether a line is requested, present, or merely mentioned. The step's prompt supplies the line names or codes to answer with and settles each choice below.

## The concepts

A **line of business** is a broad category. A **coverage** is a specific grant inside a line. Keep three states apart:

- **Requested**: the broker asks for a quote on it.
- **Present**: the packet holds that line's own policy, quote, binder, application or schedule.
- **Existing or mentioned**: the insured has it somewhere, or a document names it, but nothing asks for it or quotes it.

| Line | Short names and other labels |
|---|---|
| General liability | GL, CGL |
| Commercial property | Property |
| Businessowners policy | BOP. Property and liability in one policy for small risks |
| Commercial package | CPP, package. Two or more lines under one policy number |
| Commercial auto | Business auto, BA, AL (auto liability), APD (auto physical damage) |
| Hired and non-owned auto | HNOA, HNO |
| Workers compensation | WC, with employers liability (EL) |
| Umbrella, excess liability | UMB, XS |
| Inland marine | IM, floater, contractors equipment, motor truck cargo |
| Crime | Fidelity, employee theft |
| Cyber | Network security and privacy, data breach |
| Directors and officers | D&O. "Management liability" is a broader label (D&O, EPL, fiduciary, crime) and does not by itself name D&O. |
| Employment practices liability | EPL, EPLI |
| Fiduciary liability | FID |
| Professional liability | E&O, PL, malpractice, professional indemnity |
| Pollution | Environmental |
| Liquor liability | Dram shop |
| Garage, dealers | Garage liability, garagekeepers |

**Monoline** means one line on its own policy. **Package** means several lines as coverage parts of one policy, each with its own section, limits or premium.

## Where to look

| Place | What it tells you | Traps |
|---|---|---|
| Broker email subject and body | The lines the broker asks to quote | "Management liability renewal" or "package" names no specific line. |
| ACORD 125 Lines of Business checklist | Lines ticked for this application | Lines the checklist lacks are written in. |
| A line's own ACORD section or application | That line is applied for | A wholly blank section is only a form. |
| Quote, proposal, declarations | Lines priced, with limits and premium | "Not quoted" and optional offers are not quoted lines. |
| Certificate of insurance | Coverage the insured carries today | Evidence of existing coverage only. |
| Umbrella schedule of underlying insurance | Policies beneath the umbrella | Existing or required coverage, not requested lines. |
| Supplemental questionnaire | Exposure details | A question about an exposure is not a request for that coverage. |

## How to tell things apart

- **Requested versus listed.** On an umbrella submission the requested line is the umbrella. The underlying GL, auto and employers liability are what the insured already has.
- **Exposure versus request.** A liquor licence does not request liquor liability. Employment questions do not request EPL. A benefit plan filing does not request fiduciary. Vehicles do not request HNOA.
- **Section present versus coverage selected.** Combined applications print every coverage section. A coverage is selected when its box is ticked or a limit, retention or premium is entered for it.
- **Endorsement versus line.** Coverage that appears only as an endorsement, sub-limit or optional extension inside another line's coverage part belongs to that line. A data breach endorsement on a BOP is not a cyber line. Hired and non-owned auto endorsed onto a GL or BOP is not a commercial auto line.
- **Look-alike names.** Employee benefits liability (EBL) is a GL-related coverage for benefit administration errors, not EPL. Stop gap employers liability, used in the monopolistic workers compensation states (Ohio, North Dakota, Washington, Wyoming), is a liability endorsement, not a workers compensation policy.
- **Rejected coverage.** A rejection form, a signed waiver, "coverage rejected" or a whole-line exclusion means the line is not provided.

## Choices the prompt makes

1. **The line list and codes.** Each customer has its own names, codes and groupings. Fallback: the standard names in the table above.
2. **Email versus documents.** Some let the email's stated lines be the full answer. Fallback: the requested lines are the ones the current email asks to quote. A line the email only mentions as existing, underlying or declined coverage is not requested. When the email asks to renew the attached or expiring policies as they stand, the lines of those policies are requested. When the email does not say what to quote, use lines selected on the applications and say the email did not specify them.
3. **How to report a BOP or package.** As one line, or split into its property and liability parts. Fallback: report the package as printed and name the parts it contains.
4. **When unsure.** Over-detect or under-detect. Fallback: do not count the line and say what evidence was missing.
5. **Sub-coverages with their own premium.** Some want a separate entry. Fallback: keep it under its parent line.

## Do not assume

- Do not infer a requested line from the insured's operations, class of business or exposures.
- Do not report HNOA unless it is named in the request, selected on a form, or supplied as its own application. Covered auto symbols 8 (hired) and 9 (non-owned) on an existing auto policy show HNOA in force, not HNOA requested.
- Do not treat every line on an expiring policy as requested unless the request says to renew the programme as it stands.

## Hard cases

1. Email: "Please quote GL and excess." Attached ACORD 125 also ticks property. Under the fallback the requested lines are GL and excess, with a note that property is ticked on the form.
2. An ACORD 131 lists auto, GL and employers liability in its underlying schedule. Requested: umbrella only.
3. A BOP quote shows a "Cyber Suite" endorsement with a $50,000 limit and a $150 premium. No cyber line is present.
4. A management liability application has D&O limits filled in, EPL questions answered with no limit requested, and a blank fiduciary section. Requested: D&O only.
5. A contractor's email asks for "GL with hired and non-owned". HNOA is requested, as a coverage attached to GL. No commercial auto line is requested.
