import csv
import subprocess
import sys
from pathlib import Path

from woofix import clean_price, detect_delimiter, fix_rows


def test_commas_in_custom_header():
    for sep in (",", ";", "\t", "|"):
        custom = '"Options, A, B, C"' if sep == "," else "Options, A, B, C"
        assert detect_delimiter(sep.join(["Name", "Price", custom])) == sep


def test_semicolon_example(tmp_path):
    root = Path(__file__).resolve().parents[1]
    output = tmp_path / "products.csv"
    subprocess.run(
        [sys.executable, root / "woofix.py", root / "examples/semicolon.csv", output],
        check=True,
    )
    with output.open(encoding="utf-8", newline="") as f:
        assert list(csv.DictReader(f)) == [
            {"Name": "Coffee, ground", "Regular price": "24.99"},
            {"Name": "Tea, loose leaf", "Regular price": "8.50"},
        ]


def test_prices(): assert clean_price("Rs. 1,499")== "1499"; assert clean_price("24,99")=="24.99"
def test_fix():
 rows,err=fix_rows([{"Name":"Shoes","SKU":"S1","Price":"$10","Published":"yes"}])
 assert rows[0]["Regular price"]=="10" and rows[0]["Published"]=="1" and not err
