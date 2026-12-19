---
name: broker-and-underwriter
metadata:
  furtherai-display-name: Broker and Underwriter
  furtherai-audience: carrier, mga
description: Who the retail agent, wholesale broker, producer, agency, MGA and underwriter are in an insurance submission, how those words shift with the kind of organization receiving it, where each party is printed, and how to read their contact details. Use in a workflow step that extracts or checks broker, agency, producer or underwriter fields from submission emails, ACORD forms and applications.
---

# Broker and Underwriter

This skill explains the firms and people between an insured and an insurer and how to tell them apart. The step's prompt says what kind of organization is receiving the submission, which parties it wants, which fields to return, and how each choice below is settled.

## Who is reading

Business moves along a chain: insured, retail agent, sometimes a wholesale broker, then an insurer or MGA. The receiving organization is the one whose mailbox this submission arrived in. Words such as "broker" and "agency" mean different parties depending on where that organization sits in the chain.

| Receiving organization | "The broker" or "the agent" is | The retail agent is | "The underwriter" is |
|---|---|---|---|
| Insurer or MGA that takes business from retail agents | The retail agent who sent the submission | The same party | Its own employee |
| Insurer or MGA that takes business through wholesalers | The wholesale broker who sent the submission | A separate party, usually the agency printed on the application | Its own employee |
| Wholesale broker | Its own employee who works the account. The outside sender is the retail agent | The outside sender | A person at the insurer or MGA it approaches |
| Retail agency | Its own producer | Itself | A person at the insurer, MGA or wholesaler it approaches |
| Reinsurer | The reinsurance intermediary, when there is one. The ceding insurer takes the place of the insured and is never the broker, also when it submits directly | Not present | Its own employee |

When the prompt does not say what kind of organization is reading, treat it as an insurer or MGA: the broker is the outside party who sent the submission, and the underwriter is internal.

## The concepts

- **Agent and broker.** In law an agent represents the insurer and a broker represents the insured. In everyday submissions the two words are used for the same intermediaries. Do not read a legal distinction into which word a document uses.
- **Agency or brokerage.** The firm. Both words name a firm, never a person.
- **Retail agent or retail broker.** The agency that works directly with the insured.
- **Producer.** The licensed individual at an agency who owns the account. Forms also use "Producer" as the label for the agency itself, so a Producer field can hold a firm.
- **Account manager, CSR, marketing broker, assistant.** Agency staff who often send the email for the producer.
- **Wholesale broker.** An intermediary between the retail agent and the insurer, common on surplus lines and hard-to-place business. The wholesaler deals with the insurer, the retail agent with the insured. Both can appear in one submission as two roles, not conflicting values. One firm can act as retail agent on one account and wholesaler on another.
- **MGA or program administrator.** A firm with underwriting authority from an insurer. It is not the insurer.
- **Broker of record.** The agency the insured has appointed in writing for a policy. The letter is signed by the insured.
- **Submitting broker.** The outside party who sent this submission to the receiving organization: the wholesaler when one sits between the retail agent and an insurer or MGA, the retail agent when there is no wholesaler or when the receiving organization is the wholesaler.
- **Underwriter.** The person who evaluates the risk for an insurer or MGA.

## Where to look

| Place | What it tells you | Traps |
|---|---|---|
| From, Reply-To and display name of the first external message | Who sent the request: the submitting broker | The top From line is often an internal forwarder. |
| Signature block of that message | Name, title, firm, office, phones, email | Older quoted signatures belong to other people. |
| Body wording | "On behalf of", "submitting for", "clearing to", "broker for" followed by a person at an agency or brokerage name the broker the sender acts for | "On behalf of" followed by the insured names the insured, not a broker. The named broker's details may be only in the CC line. |
| To, CC and greeting | The underwriter addressed | A shared To address with the real underwriter in CC. |
| ACORD 125 agency block, top of page 1 | Agency name, address, contact, phone, email of the agency that prepared the application | On wholesale business this is usually the retail agent, not the sender. |
| Broker of record letter | Appointed agency and effective date | A request to change broker without the insured's signed letter is not a letter. |
| Loss run header | Agent on the prior policy | "Prepared for" names whoever ordered the report. |

## How to tell things apart

- **Internal or external.** Anyone at the receiving organization is internal. For an insurer or MGA, internal people are never the broker, and brokers, agents and insureds are never the underwriter.
- **Forwarded mail.** When an internal person forwards a request, the submitting broker is the external sender of the inner message, under its own From, Sent, To and Subject lines.
- **Retail or wholesale.** If a retail agent wrote to a wholesaler who sent it on to an insurer or MGA, the wholesaler is the submitting broker and the retail agent a separate party. Never derive one from the other. If only one is visible, the other role is unknown.
- **Firm or person.** Agency fields hold a firm. Producer and contact fields hold a person, never a firm, team name or mailbox name.
- **One person.** Name, email, phone and title come from the same person's own signature, header line or form block. Missing details stay missing.
- **Phone labels.** C, Cell, M, Mob, Mobile mark a mobile number. "Main" is an office line. T, Tel, O, Off, Office, D, Dir, Direct mark an office or direct line. F or Fax is never a phone. Ext or x marks an extension.
- **Mailboxes.** Addresses such as submissions@, underwriting@ or info@ name no person. If one sent the message, the person is whoever signed it.
- **Other parties.** Insured contacts, mortgagees, loss payees, certificate holders and premium finance companies are not brokers.

## Choices the prompt makes

Use a fallback only when the prompt is silent.

1. **Which intermediary the step wants.** The submitting broker, the retail agent, or both as separate fields. Fallback: the submitting broker.
2. **Which source names each party.** The email thread shows the submitting broker. The application's agency block shows the agency that prepared the application, which on wholesale business is the retail agent. Fallback: take the submitting broker from the thread and the retail agent from the application. When the two show different firms, they are two parties, not a conflict. When the agency block shows the submitting wholesaler's own firm, the retail agent is unknown, not the wholesaler. A form fills in details for the submitting broker only when it names the same person or firm as the thread. Some prompts instead let a person named in the form's producer field decide the broker whoever sent the email.
3. **Sender or lead.** The current sender, or the senior producer the sender works for. Fallback: the broker the message says in words it is sent for. Without such wording, the sender, unless the sender's own title is a support role (assistant, coordinator, marketing) and the same message names a producer or broker at the same firm in its signature or CC line. Then it is that person.
4. **Office or mobile.** Fallback: the office or direct number, and the mobile only when it is the only number. An unlabelled number counts as office.
5. **Internal and excluded domains.** The prompt lists them. Fallback: the domain of the mailbox that received the submission is internal.
6. **Agency name form.** As printed with office or division ("Firm - City"), or the firm name alone. Fallback: the firm name alone, without an office, city or department added after it.
7. **Underwriter.** One or several. Underwriters sit at the underwriting organization: the receiving organization itself when it is an insurer, MGA or reinsurer, and the insurer or MGA being approached when the receiving organization is a wholesale broker or retail agency. Fallback: a person there whose title or the message identifies them as the underwriter. Otherwise the person there whom the sender addresses by name, then the first named person there in To, then CC. A person identified as an assistant or intake coordinator is passed over when another is named. Nobody when only mailboxes appear.

## Do not assume

- Do not build a person's name from an email address or an agency name from a domain.
- Do not take a person from old quoted history over the people on the current message.
- Do not take a broker or underwriter from another submission or general knowledge.
- Do not report a wholesaler or MGA as the insurer or as the retail agency.
- Do not read "broker of record" in a footer or signature as a change of broker.

## Hard cases

1. An MGA underwriter forwards a message from a wholesaler's assistant that says "submitting on behalf of" a named colleague on CC. The submitting broker is the colleague and the underwriter is the forwarder. The ACORD 125 agency block names another firm: that is the retail agent, not a conflict.
2. The sender is submissions@ at an agency and the message is signed by a named account manager, with no producer named anywhere. The contact is the account manager, with the email in the signature.
3. An insurer receives a message. To is a shared underwriting mailbox, CC is a named internal person, and the greeting uses that person's first name. The underwriter is the CC person.
4. An application shows only a local agency and nothing shows who sent it to the insurer. The retail agent is that agency. The wholesale broker is unknown.
5. A marketing assistant sends the message. The signature block also lists a senior vice president at the same firm, who is on CC. With a silent prompt the broker is the senior vice president, with details from that person's own signature lines.
6. A loss run header names an agency that differs from the current sender. It is the agent on the prior policy and does not change the current broker.
7. An agent writes "submitting on behalf of our client" and names the insured. The broker is the agent who wrote the message.
8. The receiving organization is a wholesale broker. A retail agent emails one of its brokers asking for a quote. The retail agent is the outside sender. The wholesaler's own broker is internal, and the underwriter is not known until a market is approached.
