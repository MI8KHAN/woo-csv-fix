from woofix import clean_price, fix_rows
def test_prices(): assert clean_price("Rs. 1,499")== "1499"; assert clean_price("24,99")=="24.99"
def test_fix():
 rows,err=fix_rows([{"Name":"Shoes","SKU":"S1","Price":"$10","Published":"yes"}])
 assert rows[0]["Regular price"]=="10" and rows[0]["Published"]=="1" and not err
def test_check_mode(tmp_path, capsys):
    from woofix import main

    input_file = tmp_path / "products.csv"
    original = "Name,SKU\nShoes,S1\nShirt,S1\n"

    input_file.write_text(original, encoding="utf-8")

    result = main([str(input_file), "--check"])

    output = capsys.readouterr().out

    assert result == 1
    assert "duplicate SKU S1" in output
    assert input_file.read_text(encoding="utf-8") == original
    assert list(tmp_path.iterdir()) == [input_file]
