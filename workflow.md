# Process Analysis

## AS-IS
```mermaid
flowchart LR
 A[Maintain manual Excel sheet] --> B[Compare with external platform]
 B --> C[Investigate differences manually]
 C --> D[Prepare finance report]
```

## TO-BE
```mermaid
flowchart LR
 A[Download structured report] --> B[Upload report]
 B --> C[Validate and deduplicate]
 C --> D[Reconcile transactions]
 D --> E[Update wallet balances]
 E --> F[Export report]
```

## Illustrative data model

```mermaid
erDiagram
 WALLET ||--o{ TRANSACTION : contains
 WALLET {
 string wallet_id PK
 }
 TRANSACTION {
 string transaction_id PK
 string wallet_id FK
 int amount_minor
 string currency
 }
```

The demo aggregates signed movements per wallet. It does not model transfers as double-entry postings or represent the complete original financial architecture.
