import sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from nemotron_gen.scaffolder import scaffold, render_template


def test_render():
    assert render_template("hola {{nombre}}", {"nombre": "mundo"}) == "hola mundo"


def test_scaffold(tmp_path):
    tpl = tmp_path / "tpl"
    out = tmp_path / "out"
    tpl.mkdir(parents=True)
    (tpl / "README.md").write_text("# {{nombre}}\n")
    created = scaffold(tpl, out, {"nombre": "app1"})
    assert (out / "README.md").read_text() == "# app1\n"
    assert len(created) == 1
    print("GEN TESTS PASSED")


if __name__ == "__main__":
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        test_render()
        test_scaffold(td)
