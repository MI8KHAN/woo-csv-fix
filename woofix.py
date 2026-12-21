#!/usr/bin/env python3
"""Check and auto-fix WooCommerce product CSVs before import. Stdlib only."""
import argparse, csv, re
ALIASES={"price":"Regular price","regular_price":"Regular price","sale_price":"Sale price","sku":"SKU","name":"Name","title":"Name","published":"Published","type":"Type","stock":"Stock","categories":"Categories","images":"Images","image":"Images"}
def clean_price(v):
    v=(v or "").strip().replace("Rs.","").replace("Rs","").replace("$","").replace("PKR","").strip()
    if re.fullmatch(r"\d+,\d{1,2}",v): v=v.replace(",",".")
    else: v=v.replace(",","")
    return v
def fix_rows(rows):
    errors=[]; seen=set(); out=[]
    for i,row in enumerate(rows,2):
        r={}
        for k,v in row.items():
            key=ALIASES.get((k or "").strip().lower(),(k or "").strip()); r[key]=(v or "").strip()
        for col in ("Regular price","Sale price"):
            if col in r: r[col]=clean_price(r[col])
        p=r.get("Published","").lower()
        if p in ("yes","true","publish"): r["Published"]="1"
        elif p in ("no","false","draft"): r["Published"]="0"
        if not r.get("Name"): errors.append(f"Line {i}: missing Name")
        sku=r.get("SKU","")
        if sku and sku in seen: errors.append(f"Line {i}: duplicate SKU {sku}")
        seen.add(sku)
        try:
            if r.get("Sale price") and r.get("Regular price") and float(r["Sale price"])>=float(r["Regular price"]): errors.append(f"Line {i}: Sale price must be lower than Regular price")
        except ValueError: errors.append(f"Line {i}: invalid price")
        out.append(r)
    return out,errors
	
def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Check and fix WooCommerce CSV files."
    )
    parser.add_argument("input")
    parser.add_argument("output", nargs="?")
    parser.add_argument(
        "--check",
        action="store_true",
        help="Report errors without writing an output file."
    )
    args = parser.parse_args(argv)

    if args.check and args.output:
        parser.error("--check does not accept an output file.")

    if not args.check and not args.output:
        parser.error("An output file is required without --check.")

    with open(args.input, newline="", encoding="utf-8-sig") as f:
        sample = f.read(4096)
        f.seek(0)
        delim = max([",", ";", "\t", "|"], key=sample.count)
        rows = list(csv.DictReader(f, delimiter=delim))

    fixed, errors = fix_rows(rows)

    if args.check:
        for e in errors:
            print(e)
        return 1 if errors else 0

    fields = []
    for r in fixed:
        for k in r:
            if k not in fields:
                fields.append(k)

    with open(args.output, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(fixed)

    print(f"Fixed {len(fixed)} rows -> {args.output}")

    for e in errors:
        print(e)

    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
