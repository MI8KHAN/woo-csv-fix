# woo-csv-fix

Fix WooCommerce product CSV import errors before import. A tiny, dependency-free Python CLI that checks and auto-fixes supplier price lists: currency symbols (Rs, $, PKR), decimal commas (`24,99`), thousands commas, `Published=yes/no`, header aliases (`Price` -> `Regular price`), semicolon/tab delimiters, duplicate SKUs, and sale price mistakes.

## Usage
```bash
python3 woofix.py input.csv products-fixed.csv
```

Keywords: WooCommerce CSV import error, product CSV validator, fix duplicate SKU, import skipped rows, supplier price list to WooCommerce.

Not affiliated with WooCommerce/Automattic. MIT License. Contributions welcome: add one rule + one test.
