import sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from nemotron_live.watcher import LiveWatcher


def test_snapshot_detects_change(tmp_path):
    w = LiveWatcher(tmp_path, "echo hi", debounce=0.01)
    (tmp_path / "a.txt").write_text("1")
    s1 = w._snapshot()
    (tmp_path / "a.txt").write_text("2")
    s2 = w._snapshot()
    assert s1 != s2
    print("LIVE TESTS PASSED")


if __name__ == "__main__":
    import tempfile
    test_snapshot_detects_change(Path(tempfile.mkdtemp()))
