import sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from nemotron_clean.cleaner import find_duplicates


def test_dups(tmp_path):
    (tmp_path / "a.txt").write_text("misma")
    (tmp_path / "b.txt").write_text("misma")
    dups = find_duplicates(tmp_path)
    assert any(len(ps) == 2 for ps in dups.values())
    print("CLEAN TESTS PASSED")


if __name__ == "__main__":
    import tempfile
    test_dups(Path(tempfile.mkdtemp()))
