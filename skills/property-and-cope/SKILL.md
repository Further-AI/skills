---
name: property-and-cope
metadata:
  furtherai-display-name: Property and COPE
  furtherai-audience: carrier, mga
description: Commercial property reference covering locations and buildings, COPE (construction, occupancy, protection, exposure), insured values, coinsurance, valuation and deductibles. Use in a workflow step that reads property submissions, statements of values, ACORD property sections, quotes or policies.
---

# Property and COPE

This skill is written for an insurer (carrier) or MGA that receives property submissions. It explains what the property facts on a submission, schedule or policy mean. The step's prompt says which fields to return, which thresholds or code lists apply and how values are laid out.

## The concepts

- **Location (premises)**: one site, usually one street address. **Building**: one structure at a location. "Loc 1 / Bldg 2" is building 2 at location 1.
- **Construction class**: what the walls, floors and roof structure are made of. The six ISO classes: 1 Frame, 2 Joisted Masonry, 3 Non-Combustible, 4 Masonry Non-Combustible, 5 Modified Fire Resistive, 6 Fire Resistive. Open `references/construction-classes.md` when a document gives an abbreviation, a class number or a material description instead of a class name.
- **Occupancy**: what the building is used for (office, apartments, restaurant, warehouse). It is not the construction or a liability class code.
- **Protection class (PPC)**: the fire protection grade of the community, 1 (best) to 10 (no recognised protection). Split grades such as "5/9" exist.
- **Protection at the building**: sprinklers (none, partial, full or a percentage of area), fire alarm and burglar alarm (local or central station), smoke detectors.
- **Age and updates**: year built is original construction. Roof, electrical, plumbing and HVAC update years are separate facts.
- **Insured values by subject**: Building; Business Personal Property (BPP, "contents"); Business Income (BI), with or without Extra Expense, also "rental value" or "rents"; plus separately scheduled items such as stock, equipment, tenant improvements and property of others.
- **Total insured value (TIV)**: the sum of insured values for a row, a location or the account. Schedules differ on what it includes.
- **Specific vs blanket limit**: a specific limit applies to one subject at one building. A blanket limit is one amount over several buildings or subjects.
- **Valuation**: Replacement Cost (RC), Actual Cash Value (ACV, replacement cost less depreciation), functional replacement cost, extended replacement cost. Agreed Value suspends the coinsurance condition and is often printed in the valuation column.
- **Coinsurance**: the share of value (commonly 80, 90 or 100 percent) the insured must carry to avoid a penalty on partial losses.
- **Causes of loss**: Basic (named perils), Broad (more named perils), Special (open perils, "all risk"). ISO forms CP 10 10, CP 10 20 and CP 10 30.
- **Deductibles**: All Other Perils (AOP) is the general deductible. Wind/hail, named storm, hurricane, flood and earthquake deductibles are separate and are often a percentage with a minimum dollar amount.
- **BI terms**: a dollar limit, a monthly limit, or "Actual Loss Sustained" (ALS) for a stated number of months. ALS is coverage, not a missing limit.

## Where to look

| Place | What it tells you | Traps |
| --- | --- | --- |
| Statement of values (SOV) | One row per building or location with address, COPE and values | Total and header rows are not buildings. Prior-year tabs are history. Columns headed "Age" may hold a year. |
| ACORD property section (ACORD 140) | Per building: subjects of insurance with amount, coinsurance, valuation, cause of loss, deductible; construction, protection class, alarms, sprinkler percent, year built, updates | A blanket line is one limit shared by the subjects it names. Keep it and its scope apart from the scheduled amounts, and never add it to them. Blank alarm and sprinkler boxes are unanswered, not "No". |
| Declarations, quote or binder | Limits by building, blanket limits, deductibles, cause of loss | A policy-level deductible applies only within its stated scope, and only to items with no more specific deductible. |
| Loss runs | Recognise as loss history only | Not a source for locations or values. |

## How to tell things apart

- **Building number vs building count vs unit count vs stories.** Four separate columns. "# Buildings" is a count.
- **Building value vs TIV vs limit.** A building value is one component. TIV is a sum. A requested limit can be lower than TIV.
- **BPP vs property of others vs tenant improvements.** Three subjects. Do not copy one into another.
- **Year built vs renovation year vs update years.** A renovation or roof year is never the year built.
- **Valuation vs coinsurance.** "RC 90%" is replacement cost valuation with 90 percent coinsurance.
- **AOP vs wind/hail or named storm deductible.** "2% NS, $25,000 AOP" is two deductibles.
- **Cladding vs construction.** Brick veneer, stucco and siding are wall finishes. Brick veneer on wood studs is Frame.

## Choices the prompt makes

- **What TIV includes and whether to compute it.** Silent prompt: return a TIV only where the document prints one.
- **Value thresholds** (large-location limits, minimum values, reconciliation tolerance). Silent prompt: apply none and report values as stated.
- **Default protection class.** Silent prompt: never default. Report it only when stated.
- **Occupancy codes.** Customers map occupancy to their own lists. Silent prompt: return the occupancy as printed and assign no code.
- **Construction mapping**, such as folding Modified Fire Resistive into Fire Resistive or mapping a material to a class. Silent prompt: keep the six classes separate and return other wording as printed.
- **Sprinkler normalisation** (the percentage that counts as "sprinklered"). Silent prompt: return the stated value.
- **Roof age when no roof year is given.** Silent prompt: leave it unstated. Do not use year built.

## Do not assume

- Do not sum, average or allocate values across rows.
- Do not turn a percentage deductible into dollars. Its base varies by policy.
- Do not calculate a coinsurance penalty or an insurance-to-value ratio.
- Do not infer construction from year built, occupancy, value, photographs or location.
- Do not copy an account-level answer (sprinklered, alarm, update year) onto every building.
- A blank value cell is blank, not zero.

## Hard cases

1. An SOV row shows Building 2,400,000, Contents 150,000, Rents 310,000 and no TIV column. The prompt is silent on TIV. Answer: return the three values and no TIV.
2. A construction column headed "ISO Const" reads "4". Answer: Masonry Non-Combustible. With no sign that the numbers are ISO classes, return "4" as printed. Under a "PC" or "Prot" header it is protection class 4.
3. "Deductible: $10,000 AOP; 5% Wind/Hail, $50,000 min." Answer: AOP 10,000. Wind/hail is 5 percent with a 50,000 minimum, returned as stated.
4. ACORD 140 lists Building 1,000,000 and BPP 200,000 for building 1, then "Blanket Building and BPP 1,200,000". Answer: scheduled values of 1,000,000 building and 200,000 BPP, and one blanket limit of 1,200,000 shared by building and BPP. The blanket limit is not added to the scheduled values and is not a printed TIV.
