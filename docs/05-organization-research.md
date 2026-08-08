---
title: Organization and Product Research
status: researched
date: 2026-08-07
---

# Organization and product research

## Evidence labels

- **Publicly verified**: observed on a public first-party product surface or app
  store listing.
- **Locally verified**: observed in Adrian's local company/product documents.
- **User-confirmed**: supplied directly by Adrian but not independently verified.
- **Inference**: architectural recommendation derived from those facts.

## Dolphin

### Publicly verified

- Dolphin is a mobile application for finding discounts on prescription
  medications and over-the-counter products, generating pharmacy coupon codes,
  tracking savings, reminders, and advance reservations.
- It serves several stakeholder groups: patients, pharmacies, pharmaceutical
  suppliers/manufacturers, and—based on current product releases—doctors.
- Pharmacy value includes less paperwork and patient-engagement analytics.
- Supplier/manufacturer value includes discount-program management, real-time
  data, and flexible benefit design.
- The public FAQ says the application is currently available in Trinidad and
  Tobago, limits redemptions per medication, and requires prescriptions where
  applicable. The FAQ also asserts regulatory approval dated February 27, 2023;
  this assertion should be verified against the actual approval document before
  Hermes treats it as regulatory truth.
- Current app-store release notes show pharmacy-funded discounts, OTC discounts,
  Doctor Mode/referral-code work, WhatsApp verification, and stability work.
- Public entity labels are not fully aligned: the website says Dolphin was
  developed by Dolphin Health Inc., while the current Google Play and Apple App
  Store listings identify Agostini's entities as developer/seller. This may be
  historically or contractually correct, but the credential and legal ownership
  map must be confirmed before configuring integrations.
- Public app-store privacy disclosures also deserve reconciliation: Google Play
  states no third-party sharing and lists several collected data categories,
  while Apple's disclosure includes health, contact, search/browsing, sensitive,
  identifier, usage, and diagnostic data and says some data may be used for
  tracking. Treat the signed privacy/data-governance records as authoritative,
  not either store summary in isolation.
- Dolphin Connect presents a broader network strategy spanning manufacturers,
  pharmacies, insurers, doctors, and patients, with regional expansion goals.
  Its traction and financial figures are marketing/investor claims and should be
  date-stamped rather than written to memory as timeless facts.

### User-confirmed

- Dolphin is a medical discount application in the Caribbean.
- Adrian operates as project manager and lead software engineer.

### Plan consequence

Dolphin needs one organization profile with both project-management and
engineering-lead skills. It also needs the strictest memory filter: its public
product surfaces demonstrate that medication, prescription, patient, pharmacy,
and redemption data are in scope. Store only durable product context and
aggregated/de-identified operational insights in Honcho.

## Synap Technologies

### Locally verified

- Internal company documentation identifies the entity as **Synap Technologies
  LLC**, a privately held single-member Wyoming LLC.
- It is designed as a technology holding/software product company that owns,
  develops, maintains, and licenses software to regional operating partners.
- Its documented portfolio includes Hygeia/HygeiaRx and IsleStudy.
- Documented Synap responsibilities include product/IP ownership, roadmaps,
  architecture, cloud infrastructure, security, trademarks, brand, licensing,
  and billing infrastructure.
- Internal planning describes Synap as merchant of record and contains
  intercompany cost-plus, tax, invoicing, and settlement material. Those are
  working business documents requiring professional legal/tax confirmation.

### User-confirmed

- Synap owns the HygeiaRx software and is the US entity.

### Plan consequence

The Synap profile is the HygeiaRx product/IP authority. It may reason over source
code, architecture, product strategy, approved brand assets, and licensing
requirements. It must not leak those privileged materials into Hygeia's sales
workspace or treat planning documents as final legal/tax advice.

## Hygeia

### User-confirmed

- Hygeia is the Trinidad operating company.
- It has an agreement with Synap Technologies to sell HygeiaRx to pharmacies in
  the Caribbean.

### Locally verified

- Synap planning documents assign the Trinidad operator responsibility for
  regional sales, marketing, onboarding, training, support, implementation,
  territory management, and regulatory compliance.
- Those documents state that the Trinidad operator does not own the software.

### Plan consequence

Hygeia receives its own profile and memory workspace. It needs an approved
HygeiaRx product dossier and release/enablement handoffs from Synap, but not
Synap's source repositories, cloud credentials, Stripe administration, IP
working files, or unrestricted product memory.

## HygeiaRx product

### Locally verified

- HygeiaRx is a pharmacy-management ecosystem spanning cloud and on-premise
  software, designed for offline-capable pharmacy operation.
- The architecture includes Firestore as a control plane, cloud Postgres as a
  multi-tenant data plane, local Postgres for offline-first operation, SvelteKit
  portals, a Tauri client, business/data-sync APIs, and shared schemas.
- Product scope includes inventory, sales/POS, prescriptions, customers,
  suppliers, purchasing, reporting, loyalty, licensing, and synchronization.
- The local roadmap is advanced but still has explicit pre-production gates and
  environment-specific work. Live repository and deployment checks remain
  authoritative for status.

### Plan consequence

Copy an approved, non-secret `hygeiarx-product-context` skill/dossier into both
Synap and Hygeia profiles. Synap authors it; Hygeia consumes an approved version.
Do not make live source code or unrestricted shared Honcho memory the bridge.

## Sources

- <https://dolphin.health/>
- <https://dolphin.health/pharmacy>
- <https://dolphin.health/supplier>
- <https://doc.clickup.com/9014035279/p/h/8cmeguf-15054/9ca2a9271c30d51>
- <https://connect.dolphin.health/>
- <https://play.google.com/store/apps/details?gl=TT&hl=en&id=com.agostinis_innovation_lab.dolphin_prod>
- <https://apps.apple.com/app/id6474634067>
- Local Synap business summary and intercompany planning documents.
- Local HygeiaRx product, architecture, security, and roadmap documentation.

No reliable public source was found for the specific Synap Technologies/Hygeia
entities. Unrelated similarly named companies and an older Australian
`HygeiaRx` initiative were excluded.
