import sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from nemotron_docgen.docgen import generate_module


def test_function():
    src = tempfile.mkdtemp()
    p = Path(src) / "m.py"
    p.write_text('def suma(a, b):\n    """Suma dos numeros.\n\n    Args:\n        a: primero.\n    Returns:\n        la suma.\n    """\n    return a + b\n')
    md = generate_module(p)
    assert "def suma" in md
    assert "Suma dos numeros" in md
    print("DOCGEN TESTS PASSED")


if __name__ == "__main__":
    import tempfile
    test_function()
