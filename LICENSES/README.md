# Proposed licensing policy — release gate

**Status: public founding draft; licence adoption pending explicit rights-holder approval.** Public visibility does not grant permission to reuse the contents beyond applicable law and platform terms. The following proposed allocation is prepared for adoption, not a present grant. Before incorporating substantive external contributions, record rights-holder approval and provenance, add the canonical licence texts and apply notices to the relevant files. Questions, criticism and links remain welcome. Proposed:

| Scope | Proposed SPDX identifier | Rationale |
|---|---|---|
| Original hardware CAD, drawings, manufacturing specifications | CERN-OHL-S-2.0 | Strong reciprocity for covered hardware source; commercial manufacture remains allowed under terms. |
| Original software and scripts | MIT | Low-friction adoption and integration. |
| Original prose, photographs, technical documentation | CC-BY-SA-4.0 | Attribution and share-alike. |
| Original research datasets, where rights permit | CC0-1.0 | Low barriers to reuse; no private data. |

Canonical texts: [CERN OHL](https://cern-ohl.web.cern.ch/), [MIT](https://opensource.org/license/mit), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/legalcode), [CC0](https://creativecommons.org/publicdomain/zero/1.0/legalcode). For mixed files, specify applicable terms explicitly. Review interaction of hardware source and accompanying documentation licences before release. Do not apply project licences to third-party materials, Kodak trademarks, customer images or archival scans. No blanket copyright claim over historic designs. Use links and independently produced measurements; check rights and patent status per jurisdiction for commercial release. Original CAD source must accompany STEP and drawings where feasible. An NC restriction would contradict the OSHWA definition (S11).

Use a lightweight Developer Certificate of Origin-style attestation after licensing adoption: the contributor confirms they created the work or have the right to contribute it under the applicable terms, understands it is public, and retains attribution. No mandatory copyright assignment. Name and pseudonym permitted. Do not promise OSHWA certification or legal enforceability before review. The founder must approve publication of this draft as a project release; later governance controls amendments, not already granted rights.

## Adoption checklist (not yet completed)

- Confirm the founder or relevant contributors control the rights to each work being licensed; exclude employer-owned, customer-confidential and third-party material without permission.
- Approve the four proposed licences explicitly and record the approved commit, scope and effective date. For mixed works specify which terms govern each part; no unilateral licence change for existing contributions.
- Add unmodified canonical texts and the MIT copyright notice with the actual rights-holder name/year; use SPDX notices or a documented path-to-licence mapping. Scope: software and tests under MIT; original documentation and governance prose under CC BY-SA 4.0; synthetic and expressly cleared research data under CC0; future original hardware source under CERN-OHL-S-2.0. Hardware-related documentation must be assigned consistently with the hardware licence where needed.
- Update README, contribution instructions and adoption record together. Require an attestation of permission to contribute under applicable terms; preserve attribution and prior grants.
- Retain the exclusions for archival scans, trademarks, personal data and third-party content. No claim of trademark or patent clearance.

The licence itself and applicable law govern the rights granted; a constitutional vote cannot cancel rights already granted. Do not treat this checklist or the constitutional commitment as an active licence grant.
