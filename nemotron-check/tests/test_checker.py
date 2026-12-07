import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from nemotron_check.checker import check_port


def test_puerto_cerrado():
    res = check_port("127.0.0.1", 1, timeout=1)
    assert res["ok"] is False
    print("CHECK TESTS PASSED")


if __name__ == "__main__":
    test_puerto_cerrado()
