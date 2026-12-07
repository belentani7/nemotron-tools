import sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from nemotron_convert.convert import md_to_html, case_transform, csv_to_json


def test_md_html():
    out = md_to_html("# Titulo\n- item\n")
    assert "<h1>Titulo</h1>" in out
    assert "<li>item</li>" in out


def test_case():
    assert case_transform("Hola Mundo", "snake") == "hola_mundo"
    assert case_transform("hola_mundo", "camel") == "holaMundo"


def test_csv_json(tmp_path):
    p = tmp_path / "d.csv"
    p.write_text("a,b\n1,2\n3,4\n")
    j = csv_to_json(p)
    assert '"a"' in j
    print("CONVERT TESTS PASSED")


if __name__ == "__main__":
    import tempfile
    test_md_html()
    test_case()
    test_csv_json(Path(tempfile.mkdtemp()))
