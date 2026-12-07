import sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from nemotron_safe.safe import RedSegura


def test_lugar_contacto(tmp_path):
    db = tmp_path / "safe.json"
    red = RedSegura(db)
    red.add_lugar("L1", "tipo", "dir", True)
    red.add_contacto("C1", "555", "apoyo")
    assert len(red.list_lugares()) == 1
    assert len(red.list_contactos()) == 1
    assert red.list_lugares()[0]["seguro"] is True
    print("SAFE TESTS PASSED")


if __name__ == "__main__":
    import tempfile
    test_lugar_contacto(Path(tempfile.mkdtemp()))
