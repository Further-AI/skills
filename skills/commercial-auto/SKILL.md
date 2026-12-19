---
name: commercial-auto
metadata:
  furtherai-display-name: Commercial Auto
  furtherai-audience: carrier, mga
description: Commercial auto reference covering covered auto symbols, vehicle and driver schedules, motor vehicle record terms, hired and non-owned auto, and the liability, physical damage, uninsured motorist and medical payments coverages. Use in a workflow step that reads auto applications, fleet and driver lists, MVRs, quotes or business auto policies.
---

# Commercial Auto

This skill is written for an insurer (carrier) or MGA that receives commercial auto submissions. It explains how commercial auto exposure and coverage appear in documents and how to keep vehicles, drivers and coverages apart. The step's prompt says which fields to return, how the fleet is banded and which driver rules apply.

## The concepts

- **Covered auto symbol**: a number printed beside each coverage on the application or declarations that says which autos that coverage applies to. Each coverage has its own symbols. Open `references/covered-auto-symbols.md` when the step must explain or act on a symbol number.
- **Vehicle schedule**: one row per scheduled unit. Usual fields:
  - Unit number: the short line number on the schedule, not the VIN, plate or stock number.
  - Year, make, model, body type.
  - **VIN**: 17 characters on vehicles built since 1981, never containing the letters I, O or Q. Older vehicles and many trailers have shorter serial numbers.
  - **GVW** (gross vehicle weight, single unit) or **GCW** (gross combination weight, tractor with trailer).
  - Cost new ("original cost new", OCN) or stated amount.
  - Garaging address: where the unit is kept. It can differ from the mailing address.
  - Radius of operation: local (up to 50 miles), intermediate (51 to 200), long distance (over 200), or a mileage figure.
  - Class code, seating capacity, lienholder, per-vehicle deductibles.
- **Truck size classes by GVW**: light (up to 10,000 lb), medium (10,001 to 20,000), heavy (20,001 to 45,000), extra-heavy (over 45,000).
- **Power unit**: a self-propelled vehicle. Trailers are scheduled but are not power units.
- **Driver schedule**: one row per person with name, date of birth, licence number and state, and date of hire or years of experience.
- **Motor vehicle record (MVR)**: a state report on one driver showing licence status (valid, suspended, revoked), violations and convictions with dates, accidents, and points in some states.
- **Hired auto**: a vehicle the insured leases, hires, rents or borrows, other than from employees. Rated on cost of hire, or written "if any".
- **Non-owned auto**: a vehicle owned by employees or others and used in the insured's business.
- **Liability**: a combined single limit (CSL) per accident, or split limits (bodily injury per person / bodily injury per accident / property damage).
- **Physical damage**: comprehensive ("other than collision", OTC), collision, or specified causes of loss. The figures shown are deductibles. The limit is usually actual cash value or stated amount.
- **UM/UIM**: uninsured and underinsured motorists, as CSL or split limits. Rules differ by state.
- **Medical payments**: a per-person limit regardless of fault. **PIP** (personal injury protection, no-fault) is a different, state-specific coverage.

## Where to look

| Place | What it tells you | Traps |
| --- | --- | --- |
| ACORD business auto section and vehicle schedule | Coverages with symbols, limits, deductibles; vehicle rows; hired and non-owned questions | Comp and Coll boxes hold deductibles. Seating, radius, GVW and class boxes sit side by side. |
| Fleet spreadsheet | Full unit list with VIN and values | Total rows, sold units, stub lists that repeat a fuller one. |
| MVRs | Licence status and events per driver | One file can hold many drivers. Renewal, restriction and medical certificate lines are not violations. |
| Declarations, quote or binder | Symbols per coverage, limits, per-vehicle coverages | "See schedule" points elsewhere. A coverage marked rejected is not in force. |
| Loss runs | Recognise as loss history only | Not a source for vehicles or drivers. |

## How to tell things apart

- **Autos vs mobile equipment.** Excavators, forklifts, farm tractors and ATVs belong on an equipment schedule.
- **Deductible vs limit vs value.** "Comp 1,000 / Coll 2,500" are deductibles. "Stated amount 85,000" is a value.
- **Liability vs physical damage on a claim.** Damage to the insured's own vehicle is physical damage. COLL and COMP are physical damage. BI and PD are liability, and "PD" there means property damage liability.
- **Owned vs hired vs non-owned.** Symbols 8 and 9 or a cost of hire figure say nothing about owned autos.
- **Requested vs in force.** A question about rented vehicles is not a request for hired auto coverage.
- **Violation vs accident vs conviction.** Separate MVR events. An accident line does not state fault unless it says so.

## Choices the prompt makes

- **Fleet size bands** and what counts toward them (power units only, or trailers too). Silent prompt: return the count the document labels. With no printed total, count power units and trailers separately.
- **Vehicle classification**: from printed body type and GVW only, or also from knowledge of the model. Silent prompt: printed information only.
- **Driver acceptability rules**: what counts as a major or minor violation, look-back period, age limits. Silent prompt: list the events as printed and judge nothing.
- **Hired and non-owned "requested"**: explicit request only, or also when listed as underlying. Silent prompt: explicit request only.
- **VIN repair**: some prompts correct scan errors. Silent prompt: copy character for character.

## Do not assume

- Do not decode a VIN to fill year, make or model, and do not pad or trim it.
- Do not assign a weight class from a model name, or invent a threshold for "heavy".
- Do not treat a blank UM/UIM, medical payments or physical damage line as rejected or as zero.
- Do not count the same VIN twice across renewals, continuation pages or duplicate lists.
- Do not translate symbols that are not in the reference file.

## Hard cases

1. Declarations show "Liability 1; UM 2; Comp 7; Coll 7". Answer: liability applies to any auto, uninsured motorists to owned autos only, physical damage only to the autos described on the schedule that show a premium charge for comprehensive or collision, each coverage read separately.
2. A VIN column shows "1FTFW1E5XKFA1234O". Answer: a 17-character VIN cannot contain the letter O. With a silent prompt, copy it as printed and note the invalid character.
3. An application has no owned vehicles, cost of hire 15,000 and 40 employees using their own cars. Answer: hired and non-owned exposure only. There is no vehicle schedule to return.
4. A fleet lists 12 tractors and 18 trailers. The prompt asks for power units. Answer: 12.
