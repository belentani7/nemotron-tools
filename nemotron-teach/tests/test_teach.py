import sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from nemotron_teach.teach import Classroom


def test_progreso(tmp_path):
    db = tmp_path / "prog.json"
    c = Classroom(db)
    c.mark("Leccion 1", 3)
    assert c.score("Leccion 1") == 3
    assert c.score("Leccion 2") is None
    print("TEACH TESTS PASSED")


if __name__ == "__main__":
    import tempfile
    test_progreso(Path(tempfile.mkdtemp()))
