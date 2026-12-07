import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from nemotron_tui.dashboard import Dashboard


def test_tasks():
    d = Dashboard()
    d.tasks = ["a", "b"]
    assert len(d.tasks) == 2
    d.tasks.pop(0)
    assert d.tasks == ["b"]
    assert "nemotron-tui dashboard" in d.render()
    print("TUI TESTS PASSED")


if __name__ == "__main__":
    test_tasks()
