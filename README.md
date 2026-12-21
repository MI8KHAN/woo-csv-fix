# woo-csv-fix

Fix WooCommerce product CSV import errors before import. A tiny, dependency-free Python CLI that checks and auto-fixes supplier price lists: currency symbols (Rs, $, PKR), decimal commas (`24,99`), thousands commas, `Published=yes/no`, header aliases (`Price` -> `Regular price`), semicolon/tab delimiters, duplicate SKUs, and sale price mistakes.

## Usage
```bash
python3 woofix.py input.csv products-fixed.csv
```

For a semicolon-delimited supplier file with decimal commas, try
`python3 woofix.py examples/semicolon.csv products-fixed.csv`. The output
keeps `Coffee, ground` in one field and converts `24,99` to `24.99`:

```csv
Name,Regular price
"Coffee, ground",24.99
"Tea, loose leaf",8.50
```

Keywords: WooCommerce CSV import error, product CSV validator, fix duplicate SKU, import skipped rows, supplier price list to WooCommerce.

Not affiliated with WooCommerce/Automattic. MIT License. Contributions welcome: add one rule + one test.
