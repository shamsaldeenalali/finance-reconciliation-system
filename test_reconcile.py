import csv
import sqlite3
import tempfile
import unittest
from pathlib import Path
from reconcile import init, ingest, export

class ReconciliationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        init(self.db)
        self.sample = Path(__file__).resolve().parents[1] / "sample-data/transactions.csv"

    def report(self, rows):
        path = self.root / "input.csv"
        path.write_text("transaction_id,wallet_id,amount,currency\n" + rows)
        return path

    def test_valid_and_export(self):
        self.assertEqual(ingest(self.db,self.sample),(3,0))
        out = self.root / "out.csv"
        export(self.db,out)
        with out.open() as f:
            self.assertEqual(list(csv.reader(f)), [["wallet_id","currency","balance"],["WALLET-A","SAR","75.00"],["WALLET-B","SAR","40.00"]])

    def test_idempotent(self):
        ingest(self.db,self.sample)
        self.assertEqual(ingest(self.db,self.sample),(0,3))
        self.assertEqual(self.db.execute("SELECT COUNT(*) FROM transactions").fetchone()[0],3)

    def test_conflict_rolls_back(self):
        ingest(self.db,self.sample)
        with self.assertRaises(ValueError):
            ingest(self.db,self.report("NEW,WALLET-A,1.00,SAR\nDEMO-001,WALLET-A,200.00,SAR\n"))
        self.assertEqual(self.db.execute("SELECT COUNT(*) FROM transactions").fetchone()[0],3)

    def test_invalid_rolls_back(self):
        for invalid in ["BAD,WALLET-A,1.001,SAR","BAD,WALLET-A,1.00,USD","BAD,WALLET-A,NaN,SAR"]:
            with self.assertRaises(ValueError):
                ingest(self.db,self.report("NEW,WALLET-A,1.00,SAR\n"+invalid+"\n"))
            self.assertEqual(self.db.execute("SELECT COUNT(*) FROM transactions").fetchone()[0],0)
