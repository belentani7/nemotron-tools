import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from nemotron_refactor.refactor import Refactor


def test_find():
    rf = Refactor("x = 1\ny = x + 2\nprint(x)\n")
    assert rf.find_usages("x") == [(1, 0), (2, 4), (3, 6)]


def test_extract():
    rf = Refactor("a = 10 + 20\nprint(a)\n")
    out = rf.extract_variable("10 + 20", "suma", 1)
    assert "suma = 10 + 20" in out


def test_rename():
    rf = Refactor("def foo():\n    return foo\n")
    out = rf.rename("foo", "bar")
    assert "def bar():" in out and "return bar" in out
    print("REFACTOR TESTS PASSED")


if __name__ == "__main__":
    test_find()
    test_extract()
    test_rename()
