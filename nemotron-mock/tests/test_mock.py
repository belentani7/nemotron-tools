import sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from nemotron_mock.mock import MockStore


def test_add_find(tmp_path):
    db = tmp_path / "mock.db"
    store = MockStore(db)
    store.add_mock("GET", "/api/hello", 200, '{"ok": true}', {"Content-Type": "application/json"})
    m = store.find_mock("GET", "/api/hello")
    assert m is not None and m["status"] == 200
    assert store.find_mock("POST", "/api/hello") is None
    store.close()
    print("MOCK TESTS PASSED")


if __name__ == "__main__":
    import tempfile
    test_add_find(Path(tempfile.mkdtemp()))
