import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from nemotron_backup.engine import backup, restore, verify


def test_backup_restore_roundtrip(tmp_path):
    src = tmp_path / "src"
    repo = tmp_path / "repo"
    dst = tmp_path / "dst"
    src.mkdir()
    (src / "a.txt").write_text("hello world\n" * 100)
    (src / "sub").mkdir()
    (src / "sub" / "b.bin").write_bytes(bytes(range(256)) * 40)

    s1 = backup(src, repo, "snap1")
    assert s1["files"] == 2
    assert s1["chunks_new"] > 0

    s2 = backup(src, repo, "snap2")
    assert s2["chunks_new"] == 0
    assert s2["chunks_total"] == s1["chunks_total"]

    (src / "a.txt").write_text("changed content\n")
    s3 = backup(src, repo, "snap3")
    assert s3["chunks_new"] > 0

    stats = restore("snap3", repo, dst)
    assert stats["files"] == 2
    assert (dst / "a.txt").read_text() == "changed content\n"
    assert (dst / "sub" / "b.bin").read_bytes() == (src / "sub" / "b.bin").read_bytes()


def test_verify_ok_and_bad(tmp_path):
    src = tmp_path / "src_v"
    repo = tmp_path / "repo_v"
    src.mkdir()
    (src / "f.txt").write_text("x" * 1000)
    backup(src, repo, "snap")

    res = verify(repo)
    assert res["bad"] == 0
    assert res["missing"] == 0
    assert res["ok"] > 0

    import sqlite3

    conn = sqlite3.connect(repo / "index.sqlite")
    row = conn.execute("SELECT sha256 FROM chunks LIMIT 1").fetchone()
    conn.close()
    sha = row[0]
    chunk_path = repo / "chunks" / sha[:2] / sha[2:]
    chunk_path.write_bytes(b"corrupted")
    res2 = verify(repo)
    assert res2["bad"] >= 1


if __name__ == "__main__":
    import tempfile

    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        test_backup_restore_roundtrip(td)
        test_verify_ok_and_bad(td)
    print("BACKUP TESTS PASSED")
