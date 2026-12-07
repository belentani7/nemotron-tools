import hashlib
from pathlib import Path

from nemotron_sync.hashing import sha256_file, file_fingerprint


def test_sha256_matches_stdlib(tmp_path):
    p = tmp_path / "a.txt"
    p.write_bytes(b"hello world")
    assert sha256_file(p) == hashlib.sha256(b"hello world").hexdigest()


def test_fingerprint_returns_tuple(tmp_path):
    p = tmp_path / "b.txt"
    p.write_bytes(b"data")
    size, mtime_ns, digest = file_fingerprint(p)
    assert isinstance(size, int)
    assert isinstance(mtime_ns, int)
    assert len(digest) == 64
