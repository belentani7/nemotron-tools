import sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from nemotron_share.share import ShareStore


def test_create_claim(tmp_path):
    db = tmp_path / "share.db"
    store = ShareStore(db)
    f = tmp_path / "file.txt"
    f.write_text("secreto")
    tok = store.create(f, ttl=3600, max_downloads=1)
    assert store.claim(tok) == str(f.resolve())
    assert store.claim(tok) is None
    assert store.claim("inexistente") is None
    store.close()
    print("SHARE TESTS PASSED")


if __name__ == "__main__":
    import tempfile
    test_create_claim(Path(tempfile.mkdtemp()))
