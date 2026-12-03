"""Independent synthetic-data demonstration; not production accounting code."""
import argparse
import csv
import sqlite3
from decimal import Decimal, InvalidOperation
from pathlib import Path

FIELDS = ["transaction_id", "wallet_id", "amount", "currency"]

def read_records(path):
    with open(path, newline="", encoding="utf-8") as source:
        reader = csv.DictReader(source)
        if reader.fieldnames != FIELDS:
            raise ValueError("Unexpected CSV columns")
        for line, row in enumerate(reader, 2):
            try:
                if None in row or any(row.get(k) is None for k in FIELDS):
                    raise ValueError("Missing or extra fields")
                tid, wallet = row["transaction_id"].strip(), row["wallet_id"].strip()
                amount = Decimal(row["amount"])
                if not tid or not wallet or row["currency"] != "SAR":
                    raise ValueError("Invalid identifier or currency")
                if not amount.is_finite() or abs(amount) > Decimal("1000000000"):
                    raise ValueError("Invalid amount")
                minor = amount * 100
                if minor != minor.to_integral_value():
                    raise ValueError("More than two decimal places")
                yield tid, wallet, int(minor), "SAR"
            except (ValueError, InvalidOperation) as exc:
                raise ValueError(f"Invalid record on line {line}: {exc}") from exc

def init(db):
    db.execute("""CREATE TABLE IF NOT EXISTS transactions (
        transaction_id TEXT PRIMARY KEY, wallet_id TEXT NOT NULL,
        amount_minor INTEGER NOT NULL, currency TEXT NOT NULL CHECK(currency='SAR'))""")
    db.commit()

def ingest(db, path):
    inserted = skipped = 0
    with db:
        for record in read_records(path):
            existing = db.execute("SELECT transaction_id,wallet_id,amount_minor,currency FROM transactions WHERE transaction_id=?", (record[0],)).fetchone()
            if existing is not None:
                if tuple(existing) != record:
                    raise ValueError(f"Conflicting transaction ID: {record[0]}")
                skipped += 1
                continue
            db.execute("INSERT INTO transactions VALUES (?,?,?,?)", record)
            inserted += 1
    return inserted, skipped

def export(db, path):
    rows = db.execute("SELECT wallet_id,currency,SUM(amount_minor) FROM transactions GROUP BY wallet_id,currency ORDER BY wallet_id")
    with open(path, "w", newline="", encoding="utf-8") as target:
        writer = csv.writer(target)
        writer.writerow(["wallet_id","currency","balance"])
        for wallet, currency, minor in rows:
            writer.writerow([wallet, currency, f"{Decimal(minor)/100:.2f}"])

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    parser.add_argument("--db", type=Path, default=Path("demo.sqlite"))
    parser.add_argument("--output", type=Path, default=Path("balances.csv"))
    args = parser.parse_args()
    try:
        if len({p.resolve() for p in (args.report,args.db,args.output)}) != 3:
            raise ValueError("Input, database and output must be different files")
        with sqlite3.connect(args.db) as db:
            init(db)
            inserted, skipped = ingest(db, args.report)
            export(db, args.output)
        print(f"Inserted: {inserted}; skipped: {skipped}; exported: {args.output}")
    except (ValueError, OSError, sqlite3.Error) as exc:
        parser.exit(1, f"Error: {exc}\n")

if __name__ == "__main__":
    main()
