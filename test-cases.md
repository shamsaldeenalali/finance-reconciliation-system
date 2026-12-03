# Acceptance and Functional Tests

| ID | Scenario | Expected result | Requirement |
|---|---|---|---|
| TC-01 | Import three valid transactions | Three records stored; wallet A = SAR 75.00; wallet B = SAR 40.00 | FR-01, FR-05 |
| TC-02 | Reimport same report | Zero inserted; three skipped; balances unchanged | FR-03 |
| TC-03 | Existing ID with changed amount | Import rejected; database unchanged | FR-04 |
| TC-04 | Invalid amount or currency | Import rejected; no partial records | FR-02 |
| TC-05 | Export balances | CSV has wallet, currency and two-decimal balance | FR-06 |

Automated checks are provided in demo/test_reconcile.py. These tests validate the independent demo, not the employer's production platform.
