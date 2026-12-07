import sys, tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from nemotron_sync.engine import sync, scan
from nemotron_sync.state import StateDB
from nemotron_sync.comparer import compare
from nemotron_sync.config import SyncConfig
from nemotron_sync.report import ChangeReport


def _tmp():
    return Path(tempfile.mkdtemp())


def test_sync_roundtrip():
    tmp = _tmp()
    src = tmp / "src"; dst = tmp / "dst"
    src.mkdir(); dst.mkdir()
    (src / "a.txt").write_text("hello")
    (src / "sub").mkdir()
    (src / "sub" / "b.bin").write_bytes(bytes(range(256)))
    result = sync(src, dst)
    assert result["copied"] == 2
    assert (dst / "a.txt").read_text() == "hello"
    assert (dst / "sub" / "b.bin").read_bytes() == (src / "sub" / "b.bin").read_bytes()


def test_sync_skips_identical():
    tmp = _tmp()
    src = tmp / "src"; dst = tmp / "dst"
    src.mkdir(); dst.mkdir()
    (src / "same.txt").write_text("identical")
    (dst / "same.txt").write_text("identical")
    result = sync(src, dst)
    assert result["skipped"] == 1
    assert result["copied"] == 0


def test_sync_bidirectional():
    tmp = _tmp()
    src = tmp / "src"; dst = tmp / "dst"
    src.mkdir(); dst.mkdir()
    (src / "only-src.txt").write_text("a")
    (dst / "only-dst.txt").write_text("b")
    result = sync(src, dst)
    assert result["copied"] == 2
    assert (dst / "only-src.txt").read_text() == "a"
    assert (src / "only-dst.txt").read_text() == "b"


def test_sync_delete():
    tmp = _tmp()
    src = tmp / "src"; dst = tmp / "dst"
    src.mkdir(); dst.mkdir()
    (src / "keep.txt").write_text("keep")
    (dst / "remove.txt").write_text("remove")
    result = sync(src, dst, delete=True)
    assert result["deleted"] == 1
    assert not (dst / "remove.txt").exists()


def test_state_cache():
    tmp = _tmp()
    src = tmp / "src"; dst = tmp / "dst"
    state_db = tmp / "state.sqlite"
    src.mkdir(); dst.mkdir()
    (src / "file.txt").write_text("content")
    state = StateDB(state_db)
    result1 = sync(src, dst, state=state)
    assert result1["copied"] == 1
    state.close()
    state2 = StateDB(state_db)
    result2 = sync(src, dst, state=state2)
    assert result2["skipped"] == 1
    state2.close()


def test_compare():
    tmp = _tmp()
    src = tmp / "src"; dst = tmp / "dst"
    src.mkdir(); dst.mkdir()
    (src / "only-src.txt").write_text("x")
    (dst / "only-dst.txt").write_text("y")
    (src / "same.txt").write_text("same")
    (dst / "same.txt").write_text("same")
    (src / "diff.txt").write_text("src")
    (dst / "diff.txt").write_text("dst")
    diff = compare(src, dst)
    assert diff.summary()["only_in_source"] == 1
    assert diff.summary()["only_in_destination"] == 1
    assert diff.summary()["different"] == 1
    assert diff.summary()["identical"] == 1


def test_config_save_load():
    tmp = _tmp()
    cfg = SyncConfig(source=tmp / "s", destination=tmp / "d")
    cfg_path = tmp / "cfg.json"
    cfg.save(cfg_path)
    loaded = SyncConfig.load(cfg_path)
    assert loaded.source == cfg.source
    assert loaded.destination == cfg.destination


def test_report():
    report = ChangeReport(str(Path("s")), str(Path("d")), dry_run=False)
    report.add_copied("a.txt")
    report.add_skipped("b.txt")
    report.add_error("c.txt")
    text = report.to_text()
    assert "Copied: 1" in text
    assert "+ a.txt" in text
    j = report.to_json()
    assert '"copied_count": 1' in j


if __name__ == "__main__":
    test_sync_roundtrip()
    test_sync_skips_identical()
    test_sync_bidirectional()
    test_sync_delete()
    test_state_cache()
    test_compare()
    test_config_save_load()
    test_report()
    print("SYNC TESTS PASSED")
