from woofix import clean_price, fix_rows
def test_prices(): assert clean_price("Rs. 1,499")== "1499"; assert clean_price("24,99")=="24.99"
def test_fix():
 rows,err=fix_rows([{"Name":"Shoes","SKU":"S1","Price":"$10","Published":"yes"}])
 assert rows[0]["Regular price"]=="10" and rows[0]["Published"]=="1" and not err


def test_check_only(tmp_path, monkeypatch, capsys):
    import sys
    from woofix import main

    monkeypatch.chdir(tmp_path)
    source = tmp_path / "input.csv"
    original = "Name,SKU\nCoffee,A1\nTea,A1\n"
    source.write_text(original, encoding="utf-8")
    monkeypatch.setattr(sys, "argv", ["woofix", "input.csv", "--check"])
    assert main() == 1
    assert capsys.readouterr().out == "Line 3: duplicate SKU A1\n"
    assert source.read_text(encoding="utf-8") == original
    assert list(tmp_path.iterdir()) == [source]

    source.write_text("Name,SKU\nCoffee,A1\n", encoding="utf-8")
    assert main() == 0
    assert capsys.readouterr().out == ""
    assert list(tmp_path.iterdir()) == [source]
