from woofix import clean_price, fix_rows
def test_prices(): assert clean_price("Rs. 1,499")== "1499"; assert clean_price("24,99")=="24.99"
def test_fix():
 rows,err=fix_rows([{"Name":"Shoes","SKU":"S1","Price":"$10","Published":"yes"}])
 assert rows[0]["Regular price"]=="10" and rows[0]["Published"]=="1" and not err

def test_stock_aliases():
    for header in ("qty", "quantity", " Qty ", "QUANTITY", "Stock"):
        rows, errors = fix_rows([{"Name": "Shoes", header: " 0 "}])
        assert not errors
        assert rows == [{"Name": "Shoes", "Stock": "0"}]
