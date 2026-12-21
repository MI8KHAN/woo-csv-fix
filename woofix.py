#!/usr/bin/env python3
"""Check and auto-fix WooCommerce product CSVs before import. Stdlib only."""
import csv, re, sys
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
def detect_delimiter(header):
    # Prefer recognizable columns over punctuation in custom headers.
    # Decimal commas and product descriptions in data rows get no vote.
    def score(delimiter):
        fields = next(csv.reader([header], delimiter=delimiter))
        known = sum(field.strip().lower() in ALIASES for field in fields)
        return known, len(fields)

    return max([",", ";", "\t", "|"], key=score)

def main():
    if len(sys.argv)!=3: raise SystemExit("Usage: woofix.py input.csv products-fixed.csv")
    with open(sys.argv[1],newline="",encoding="utf-8-sig") as f:
        delim = detect_delimiter(f.readline())
        f.seek(0)
        rows=list(csv.DictReader(f,delimiter=delim))
    fixed,errors=fix_rows(rows)
    fields=[]
    for r in fixed:
        for k in r:
            if k not in fields: fields.append(k)
    with open(sys.argv[2],"w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(fixed)
    print(f"Fixed {len(fixed)} rows -> {sys.argv[2]}")
    for e in errors: print(e)
    return 1 if errors else 0
if __name__=="__main__": raise SystemExit(main())
