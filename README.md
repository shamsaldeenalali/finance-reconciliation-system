# Finance Reconciliation System
[![Finance System Tests](https://github.com/shamsaldeenalali/finance-reconciliation-system/actions/workflows/tests.yml/badge.svg)](https://github.com/shamsaldeenalali/finance-reconciliation-system/actions/workflows/tests.yml)
**Business Systems Analysis | Financial Operations | Data Validation**

A portfolio case study inspired by my work as an Information Systems Analyst in the travel services sector. The original internal solution uses WordPress/PHP; this public repository presents a sanitized business analysis and an independent Python/SQLite demonstration of reconciliation rules.

## Business problem

Manual Excel reconciliation against an external operational platform made agent balances and invoices difficult to organize, verify and reconcile consistently. Repeated imports also risked duplicate calculations.

## Proposed workflow

```mermaid
flowchart TD
  A[External platform report] --> B[Import and validate records]
  B --> C{Transaction already recorded?}
  C -- Yes --> D[Skip exact duplicate]
  C -- No --> E[Record transaction]
  E --> F[Calculate wallet balances]
  D --> F
  F --> G[Export reconciliation report]
```

## My contribution

- Analyzed the manual process and stakeholder needs.
- Defined business rules for importing, matching and reconciling records.
- Developed and tested an internal finance workflow with Excel reporting.
- Validated system behavior and investigated exceptions.

## Repository guide

- [Business requirements](business-requirements.md)
- [Functional requirements](functional-requirements.md)
- [Process workflows](workflow.md)
- [Test cases](test-cases.md)
- [Synthetic sample data](sample-data/transactions.csv)
- [Runnable demonstration](demo/reconcile.py)

## Run the demonstration

Python 3.10+; no additional packages.

```bash
python demo/reconcile.py sample-data/transactions.csv --db demo.sqlite --output balances.csv
python demo/reconcile.py sample-data/transactions.csv --db demo.sqlite --output balances.csv
python -m unittest discover -s demo -p 'test_*.py' -v
```

The second import should skip existing transactions without changing balances.

## Confidentiality and limitations

The dataset, wallet identifiers, business rules in the demonstration and code are illustrative. No real customer, financial, government-platform or company source data is included. The demo is not a production accounting system; it does not implement authorization, bank integration, invoice matching, Excel parsing, or statutory reporting. Business requirements are a reconstructed portfolio draft, not a signed-off employer specification.
