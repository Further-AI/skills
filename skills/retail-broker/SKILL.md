---
name: retail-broker
metadata:
  furtherai-display-name: Retail Broker
description: Who the retail agent, wholesale broker, producer, account manager and carrier-side underwriter are in an insurance submission, where each is printed, and how to read their contact details. Use in a workflow step that extracts or checks broker, agency, producer or underwriter fields from submission emails, ACORD forms and applications.
---

# Retail Broker

This skill explains the firms and people between an insured and an insurer and how to tell them apart. The step's prompt says which of them it wants, which fields to return, and how each choice below is settled.

## The concepts

- **Retail agent or retail broker.** The agency that works directly with the insured. "Agency" and "brokerage" both name the firm.
- **Producer.** The individual at an agency who owns the account. A person, although forms sometimes print the agency name in a field labelled Producer.
- **Account manager, CSR, marketing broker, assistant.** Agency staff who often send the email for the producer.
- **Wholesale broker.** An intermediary between the retail agent and the insurer, common on surplus lines business. The wholesaler deals with the insurer, the retail agent with the insured. Both can appear in one submission as two roles, not conflicting values.
- **MGA or program administrator.** A firm with underwriting authority from an insurer. It is not the insurer.
- **Broker of record.** The agency the insured has appointed in writing for a policy. The letter is signed by the insured.
- **Submitting broker.** Whoever sent this submission to the receiving organization. When a wholesaler sits between the retail agent and an insurer or MGA, the wholesaler is the submitting broker to the insurer or MGA. When the receiving organization is itself the wholesaler, the retail agent is the submitting broker.
- **Underwriter.** The person at the receiving organization who evaluates the risk.

## Where to look

| Place | What it tells you | Traps |
|---|---|---|
| From, Reply-To and display name of the first external message | Who sent the request | The top From line is often an internal forwarder. |
| Signature block of that message | Name, title, firm, office, phones, email | Older quoted signatures belong to other people. |
| Body wording | "On behalf of", "submitting for", "clearing to", "broker for" name the person the sender acts for | That person's details may be only in the CC line. |
| To, CC and greeting | The underwriter addressed | A shared To address with the real underwriter in CC. |
| ACORD 125 agency block, top of page 1 | Agency name, address, contact, phone, email | On wholesale business this is usually the retail agent, not the sender. |
| Broker of record letter | Appointed agency and effective date | A request to change broker without the signed letter is not a letter. |
| Loss run header | Agent on the prior policy | "Prepared for" names whoever ordered the report. |

## How to tell things apart

- **Internal or external.** Anyone at the receiving organization is internal and is never the broker. Brokers, agents and insureds are never the underwriter.
- **Forwarded mail.** When an internal person forwards a request, the broker is the external sender of the inner message, under its own From, Sent, To and Subject lines.
- **Retail or wholesale.** If a retail agent wrote to a wholesaler who sent it on to an insurer or MGA, the wholesaler is the submitting broker and the retail agent a separate party. Never derive one from the other. If only one is visible, the other role is unknown.
- **Firm or person.** Agency fields hold a firm. Producer and contact fields hold a person, never a firm, team name or mailbox name.
- **One person.** Name, email, phone and title come from the same person's own signature, header line or form block. Missing details stay missing.
- **Phone labels.** C, Cell, M, Mob, Mobile mark a mobile number. "Main" is an office line. T, Tel, O, Off, Office, D, Dir, Direct mark an office or direct line. F or Fax is never a phone. Ext or x marks an extension.
- **Mailboxes.** Addresses such as submissions@, underwriting@ or info@ name no person. If one sent the message, the person is whoever signed it.
- **Other parties.** Insured contacts, mortgagees, loss payees, certificate holders and premium finance companies are not brokers.

## Choices the prompt makes

Use a fallback only when the prompt is silent.

1. **Which intermediary "broker" means.** Submitting broker, retail agent, or both as separate fields. Fallback: the submitting broker.
2. **Email or form.** The email thread decides the broker, or the ACORD 125 producer decides whoever sent the email. Fallback: the email thread. A form fills only details the thread lacks for the same person or firm.
3. **Sender or lead.** The current sender, or the senior producer the sender works for. Fallback: the person the message says in words it is sent for. Without such wording, the sender, unless the sender's own title is a support role (assistant, coordinator, marketing) and the same message names a producer or broker at the same firm in its signature or CC line. Then it is that person.
4. **Office or mobile.** Fallback: the office or direct number, and the mobile only when it is the only number. An unlabelled number counts as office.
5. **Internal and excluded domains.** The prompt lists them. Fallback: the domain of the mailbox that received the submission is internal.
6. **Agency name form.** As printed with office or division ("Firm - City"), or the firm name alone. Fallback: the firm name alone, without an office, city or department added after it.
7. **Underwriter.** One or several. Fallback: the internal person the broker addresses by name, then the first named internal person in To, then CC. Nobody when only mailboxes appear.

## Do not assume

- Do not build a person's name from an email address or an agency name from a domain.
- Do not take a person from old quoted history over the people on the current message.
- Do not take a broker or underwriter from another submission or general knowledge.
- Do not report a wholesaler or MGA as the insurer or as the retail agency.
- Do not read "broker of record" in a footer or signature as a change of broker.

## Hard cases

1. An underwriter forwards a message from a wholesaler's assistant that says "submitting on behalf of" a named colleague on CC. The broker is the colleague and the underwriter is the forwarder. The ACORD 125 agency block names another firm: that is the retail agent, not a conflict.
2. The sender is submissions@ at an agency and the message is signed by a named account manager, with no producer named anywhere. The contact is the account manager, with the email in the signature.
3. To is a shared underwriting mailbox, CC is a named internal person, and the greeting uses that person's first name. The underwriter is the CC person.
4. An application shows only a local agency and nothing shows who sent it to the insurer. The retail agent is that agency. The wholesale broker is unknown.
5. A marketing assistant sends the message. The signature block also lists a senior vice president at the same firm, who is on CC. With a silent prompt the broker is the senior vice president, with details from that person's own signature lines.
6. A loss run header names an agency that differs from the current sender. It is the agent on the prior policy and does not change the current broker.
