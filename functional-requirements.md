# Functional Requirements

| ID | Requirement | Acceptance criterion | Traceability |
|---|---|---|---|
| FR-01 | Import a structured transaction report | A correctly formatted report can be processed. | BR-01 |
| FR-02 | Validate required fields, transaction IDs, currency and amounts | Malformed or invalid input is rejected with an error; no partial changes persist. | BR-05 |
| FR-03 | Prevent duplicates using stable transaction identifiers | Reimporting the same record results in one stored transaction. | BR-02 |
| FR-04 | Detect conflicting records | An existing ID with different values rejects the import; existing balances stay unchanged. | BR-05 |
| FR-05 | Calculate wallet balances from accepted records | Credits increase and debits reduce the correct wallet balance. | BR-03 |
| FR-06 | Export reconciliation results | The exported report shows each wallet's calculated balance. | BR-04 |

Production requirements (not implemented in demo): authorized finance roles, audit history, Excel import/export, invoice matching and reconciliation with external platform totals.

Demo design choices: SAR only, integer minor units (halalas), exact duplicates skipped, conflicting records rejected atomically. These are proposed illustrative rules, not assertions about the original production code.
