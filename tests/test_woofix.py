from woofix import clean_price, fix_rows
def test_prices(): assert clean_price("Rs. 1,499")== "1499"; assert clean_price("24,99")=="24.99"
def test_fix():
 rows,err=fix_rows([{"Name":"Shoes","SKU":"S1","Price":"$10","Published":"yes"}])
 assert rows[0]["Regular price"]=="10" and rows[0]["Published"]=="1" and not err

def test_supplier_prices():
    rows, errors = fix_rows([{"Name": "Desk", "Price": "1.299,99 €", "sale_price": "€999,50"}])
    assert not errors
    assert rows[0]["Regular price"] == "1299.99"
    assert rows[0]["Sale price"] == "999.50"
    assert clean_price("1.234.567,8") == "1234567.8"
    assert clean_price("£1,299.99") == "1299.99"
    assert clean_price("1.299") == "1.299"
