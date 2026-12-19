---
name: insured-identity
metadata:
  furtherai-display-name: Insured Identity and Addresses
  furtherai-audience: carrier, mga
description: How to identify the insured in a submission or policy (first named insured, additional named insureds, legal name, DBA, entity type, FEIN) and how to keep its mailing, physical and other parties' addresses apart. Use in a workflow step that extracts or checks the insured's name, identifiers, addresses, years in business or website.
---

# Insured Identity and Addresses

This skill is written for an insurer (carrier) or MGA that receives submissions. It explains who the insured is, which names and numbers belong to it, and which address is which. The step's prompt names the fields and settles each choice below.

## The concepts

- **Named insured.** The person or legal entity the policy is issued to. On an application, the applicant.
- **First named insured.** The first name listed. Under standard policy conditions it is responsible for the premium and receives notices such as cancellation for all named insureds.
- **Additional named insured.** Another entity or person listed as a named insured, such as an affiliate or co-owner.
- **Additional insured.** A third party covered by endorsement, such as a landlord. Not a named insured.
- **Legal name.** The registered name with its suffix: Inc., Corp., LLC, LP, LLP, Ltd., PC.
- **DBA (d/b/a, doing business as, trade name, t/a, operating as).** A name the same legal entity trades under. Not a separate entity, and usually without a suffix of its own. In "ABC Corp dba XYZ", the legal name is "ABC Corp" and the DBA is "XYZ".
- **a/k/a (also known as).** Another name for the same person or entity. It is a trade name only when it names a business the insured trades as. A second spelling of a person's name is an alias, not a DBA.
- **FEIN (EIN, Federal ID, Tax ID).** Nine digits, printed NN-NNNNNNN. A sole proprietor may show a Social Security number instead.
- **Mailing address.** Where correspondence goes. May be a PO Box or a management company.
- **Physical address, premises, risk location.** A street address where the insured operates or that is being insured. A PO Box is never one.
- **Insured contact.** A person on the insured's side, such as an owner, controller, risk manager or office manager. The ACORD 125 contact information section lists them by type, for example inspection contact and accounting records contact.
- **c/o (care of).** Mail is delivered through another party, often a property manager. **Attn** names a person or department. The c/o party is not a named insured.

## Where to look

| Place | What it tells you | Traps |
|---|---|---|
| ACORD 125 applicant block, "Name (First Named Insured) and Mailing Address" | Legal name, DBA, mailing address, FEIN, entity type boxes, website | The name box can hold several entities or a c/o line. |
| Declarations page or binder, labelled Named Insured | Name as issued, mailing address | An unlabelled block at the top is often the agency. "See schedule" is a pointer, not a name. |
| Named insured schedule or endorsement | Every additional named insured | An address listed there is that entity's, not a premises. |
| ACORD 125 premises section, location schedule, schedule of values | Physical locations | Not the mailing address unless a document says so. |
| Email subject and body | The account presented, often by trade name | Informal names. |
| Loss runs, financial statements | Earlier or related names | A name found only here is not a DBA and does not replace the applicant. |

## How to tell things apart

- **Insured or another party.** The broker, insurer, MGA, email sender, lender, mortgagee, loss payee, certificate holder and management company are not the insured unless a document lists them as a named insured.
- **DBA or separate entity.** A second name with its own legal suffix is normally another entity, not a DBA. A project or location name is not a DBA either. A DBA needs explicit wording joining it to the insured.
- **Joined names.** "A LLC & B Corp" is two entities, the first being the first named insured. Individuals named jointly are one named insured entry.
- **Same name or different.** A name with or without its suffix, DBA label or punctuation is the same name, and so are the short and spelled-out forms of one suffix (Inc. and Incorporated, Corp. and Corporation). A different substantive word or a different legal form (Inc. against LLC) means a different entity.
- **FEIN or another number.** Policy, account, license, phone, NAICS and USDOT numbers are not the FEIN. When entity names and FEINs are printed in separate lists, pair them only where the document pairs them.
- **Mailing or physical.** Use the label: Mailing or Correspondence against Location, Premises, Property, Risk or Physical. One unlabelled address can be both. "Same as" means copy the address it points to.
- **Whose address.** An address beside another party's name or in a role section (loss payee, mortgagee, additional insured, certificate holder, producer) belongs to that party, as do addresses and websites in signatures.
- **One block.** Street, city, state and ZIP come from the same address block. Never fill a missing part from another address.
- **Address lines.** Street first, then suite, unit or floor, then city, state, ZIP. Keep hyphenated house numbers and ZIP leading zeros.
- **Insured contact or someone else.** An insured contact has an address on the insured's own domain, is listed under the named insured, or sits in the application's contact section. A public mail provider is normal for a small owner. Brokers, underwriters, certificate holders, mortgagees, loss payees and vendors are never the insured contact.
- **Separate facts.** Year established is not year of current ownership. State of formation is not the state of an address.

## Choices the prompt makes

Use a fallback only when the prompt is silent.

1. **DBA in the name.** Strip it, keep it as printed, or return it separately. Fallback: legal name without the DBA, with the DBA reported separately when the step has a place for it.
2. **Which document wins for the name.** Application, declarations, or email. Fallback: the labelled named insured on the current application, then issued declarations, then the email, taking the first named insured when several are listed. Loss runs never override.
3. **PO Box.** Allowed as the mailing address or not, and which line it takes beside a street address. Fallback: a PO Box is a valid mailing address and never a physical or premises address.
4. **One address for two roles.** Fallback: a single unlabelled street address serves as mailing and physical. A single unlabelled PO Box is the mailing address only. A labelled mailing address is not reused as a risk location.
5. **c/o and Attn lines.** Dropped, or kept on an address line. Fallback: left out of name and address.
6. **Entity type from the suffix.** Fallback: a ticked box or stated type, else the suffix of the legal name before any DBA.
7. **Years in business.** Stated only, or computed from a start date to a reference date. Fallback: stated only.
8. **Website.** Stated only, or inferred from the insured's email domain. Fallback: stated only.

## Do not assume

- Do not expand an abbreviated name, add a suffix or correct spelling from outside knowledge.
- Do not derive a website from a business or DBA name, or from a broker's domain.
- Do not geocode, complete an address or guess a county.

## Hard cases

1. Named insured box: "Ridgeline Holdings LLC; Ridgeline Farms Inc dba Valley Fresh". Two named insureds. The first is Ridgeline Holdings LLC. Valley Fresh is the DBA of the second entity, not of the first.
2. Applicant block shows "PO Box 12, Dayton OH 45401" and the premises section shows a street address. Mailing is the PO Box with its own ZIP and physical is the street address.
3. Mailing block: "Oak Court Apartments LLC, c/o Summit Property Management, 400 Main St Ste 200". The named insured is Oak Court Apartments LLC. Summit is the mail recipient, not a named insured.
4. The email subject uses a trade name. The application and declarations agree on a legal name. The legal name stands. The trade name is a DBA only if a document links them.
5. The application lists three entities in one box and three FEINs in another with no pairing. No FEIN is assigned to any entity.
