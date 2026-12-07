import tempfile
from pathlib import Path

from nemotron_sync.engine import sync


def test_bidirectional_copies_missing_files():
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "src"
        dst = Path(tmp) / "dst"
        src.mkdir()
        dst.mkdir()
        (src / "only-src.txt").write_text("a")
        (dst / "only-dst.txt").write_text("b")

        result = sync(src, dst)
        assert result["copied"] == 2
        assert (dst / "only-src.txt").read_text() == "a"
        assert (src / "only-dst.txt").read_text() == "b"


def test_skips_identical_files():
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "src"
        dst = Path(tmp) / "dst"
        src.mkdir()
        dst.mkdir()
        (src / "same.txt").write_text("identical")
        (dst / "same.txt").write_text("identical")

        result = sync(src, dst)
        assert result["skipped"] == 1
        assert result["copied"] == 0
