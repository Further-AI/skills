---
name: insurance-documents
metadata:
  furtherai-display-name: Insurance Documents and ACORD Forms
  furtherai-audience: carrier, mga
description: How to recognise each common document in a commercial insurance submission or policy file, and what each ACORD form and section holds. Use in a workflow step that classifies submission documents or needs to know which document or form section carries a given fact.
---

# Insurance Documents and ACORD Forms

This skill is written for an insurer (carrier) or MGA that receives submissions and policy files from outside brokers. It teaches how to recognise each common insurance document from its content and where the ACORD forms keep their information. The step's prompt supplies the category list and settles each choice below. Open `references/acord-forms.md` when a document shows an ACORD form number or a step needs to know which form or section holds a field.

## The concepts

A placement produces documents in order: the broker's **submission** (email, applications, schedules, loss history), the carrier's **quote**, the broker's **bind order**, the **binder** from the carrier or its authorised agent, then the **policy**.

| Document | How to recognise it |
|---|---|
| Email | From, To, Subject and Sent headers. Each attachment is a separate document. |
| ACORD application | ACORD logo, form number and edition date in the lower left corner, fixed labelled boxes. |
| Carrier application | Same role, on a carrier's or broker's own form. |
| Supplemental application | A questionnaire for one class or line (contractors, habitational) adding detail to the main application. |
| Statement of values (SOV) | A table with one row per location or building: address, construction, year built, values. Usually a spreadsheet. |
| Loss run | A carrier's claims listing by policy term: claim numbers, loss dates, paid and reserved amounts, valuation date. Recognise it only. |
| Financial statements | Balance sheet, income statement, cash flow, notes, often with an accountant's report (audited, reviewed or compiled). |
| Motor vehicle record (MVR) | A state record for one driver: licence status, violations, accidents. |
| Broker of record (BOR) letter | A letter signed by the insured appointing an agency for named policies or lines. |
| Quote, proposal, indication | Offered terms, limits and premium, not yet bound. Often lists subjectivities. |
| Bind order | The broker's or insured's request to bind, usually an email. |
| Binder | Confirmation that coverage is bound, issued before the policy by the carrier or by an agent holding its binding authority, with a binder or policy number and effective date. |
| Declarations page | The first pages of an issued policy: named insured, policy number, policy period, limits, premium, forms list. |
| Policy | Declarations, schedule of forms, coverage forms and endorsements. |
| Certificate of insurance | A one-page summary of policies and their listed periods, issued to a certificate holder for information. |

## Where to look

| Place | What it tells you | Traps |
|---|---|---|
| Title and first page | The document's own name for itself | A PDF can bundle several documents. Classify page groups. |
| Lower left corner of a form | Form number and edition date | The edition date is not a policy or signature date. |
| Letterhead and signature block | Who issued it: carrier, broker or insured | A broker's proposal is not a carrier quote. |
| Workbook tabs | Each tab can be a different document | An empty template tab is not that document. |

## How to tell things apart

- **Quote versus binder versus policy.** A quote offers. A binder confirms coverage is bound. It comes from the carrier or from an agent with binding authority (a signed, issued ACORD 75 on agency letterhead that names the insurer is a binder; an unsigned or draft one is not), and it confirms binding where a bind order asks for it. A policy has declarations and attached forms. A policy number with a policy period and endorsements points to a policy.
- **Binder versus bind order.** A file named "Binder" whose first page is an email is a bind order or correspondence.
- **Specimen forms.** Sample policy wording, often watermarked "specimen" or "sample", shows what a form says in general. It proves no limit or premium for this insured. A quote with specimen forms attached is still a quote.
- **Certificate versus declarations.** A certificate summarises policies for a third party and says it confers no rights.
- **Application versus quote.** ACORD applications are the insured's request. Their premium boxes are normally blank and are not a quoted premium.
- **SOV versus rent roll.** A rent roll lists tenants and rents. A location list without values is not an SOV.
- **Not documents.** Email signature images, logos and tracking pixels.
- **Authority inside a policy.** An endorsement changes only the form or declarations item it names, from its own effective date. Read the terms in effect on the date in question: an endorsement issued now and effective later does not yet replace the earlier term. When two endorsements touch the same item, go by their effective dates and wording, not by issue date or page order.

## Choices the prompt makes

1. **The category list.** Each customer has its own classes and may merge or split them. Fallback: the document names in the table above.
2. **Quote versus specimen.** One quote document, or specimen pages classed apart. Fallback: one quote document; never read terms from the specimen pages.
3. **Binders and no known loss letters.** Some group binders with quotes or policies, and no known loss letters with loss runs. Fallback: each is its own class.
4. **File or page level.** Fallback: one class per file, by the content that fills most of it, naming other content found.
5. **Which document wins when two disagree.** Fallback: an issued carrier document over a broker summary of it, and the later of two versions of the same document. Report the conflict.

## Do not assume

- Do not classify from the file name. It is only a hint.
- Do not count a document as present because an email says it is attached or will follow.
- Do not treat a document as signed unless a signature, e-signature or typed name fills the signature block.
- Do not assign a purpose to an ACORD form number that is not in `references/acord-forms.md`. Report the number and the title printed on the form.

## Hard cases

1. "Binder.pdf" opens with From, To and Subject lines saying "please bind effective 7/1". It is a bind order.
2. A 60-page PDF titled "Quotation" has 50 pages of forms watermarked "SPECIMEN". It is a quote. Limits come from the quotation pages only.
3. A workbook has tabs "Application", "SOV" and an unfilled "Supplement" tab. It holds an application and an SOV. The supplement is not present.
4. A carrier report shows one policy number, a valuation date and "No claims reported". It is a loss run. A signed letter saying "no known losses" is a no known loss letter.
5. A statement lists an owner's home and net worth. It is a personal financial statement, not the insured business's financial statement.
